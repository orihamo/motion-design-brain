"""Read a local short film. Save only a text ledger, next to this script."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import re
import statistics as stats
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXTENSIONS = {".mp4", ".webm", ".mkv", ".mov", ".avi", ".m4v", ".mxf"}
ALLOWED = "mov,matroska,webm,avi,mxf"
HEADER = re.compile(r"^frame:(\d+)\s+pts:\s*(-?\d+)\s+pts_time:\s*(\S+)")


def run(*args):
    p = subprocess.run(args, stdin=subprocess.DEVNULL, capture_output=True,
                       encoding="utf-8", errors="replace")
    if p.returncode or p.stderr.strip():
        raise ValueError(f"{args[0]} reported errors. {p.stderr[:450]}")
    return p.stdout


def inspect(path):
    keys = ("stream=index,codec_type,sample_rate,time_base,avg_frame_rate,start_time,duration,nb_frames"
            ":stream_disposition=attached_pic"
            ":frame=stream_index,pts,best_effort_timestamp,duration,nb_samples")
    data = json.loads(run("ffprobe", "-v", "error", "-protocol_whitelist", "file",
                          "-format_whitelist", ALLOWED, "-show_entries", keys, "-of", "json", str(path)))
    streams = [s for s in data["streams"] if not s.get("disposition", {}).get("attached_pic")]
    video = [s for s in streams if s["codec_type"] == "video"]
    audio = [s for s in streams if s["codec_type"] == "audio"]
    if not video:
        raise ValueError("No video stream found.")
    return video, audio, data["frames"]


def measure(path, stream, filters):
    is_video = stream["codec_type"] == "video"
    raw = run("ffmpeg", "-v", "error", "-nostdin", "-copyts", "-xerror",
              "-protocol_whitelist", "file", "-format_whitelist", ALLOWED, "-i", str(path),
              "-map", f"0:{stream['index']}", "-vf" if is_video else "-af",
              filters, "-f", "null", "-")
    rows = []
    for line in raw.splitlines():
        if line.startswith("frame:"):
            m = HEADER.match(line)
            if not m or int(m[1]) != len(rows):
                raise ValueError("Non-contiguous frame index or missing PTS in FFmpeg output.")
            rows.append({"pts": int(m[2]), "time": float(m[3])})
        elif line.startswith(("lavfi.signalstats.", "lavfi.scd.", "lavfi.astats.Overall.")):
            key, value = line.split("=", 1)
            if key.rsplit(".", 1)[-1] in {"YAVG", "YHIGH", "YDIF", "UDIF", "VDIF", "score",
                                         "Number_of_samples", "RMS_level", "Peak_level"}:
                rows[-1][key.rsplit(".", 1)[-1]] = float(value)
    if not rows:
        raise ValueError("No measured frames. Check input and filter support.")
    return rows


def six(value):
    return round(value, 6)


def decoded_times(stream, frames):
    tb = float(Fraction(stream["time_base"]))
    result = []
    for frame in frames:
        if frame["stream_index"] != stream["index"]:
            continue
        pts = frame.get("pts", frame.get("best_effort_timestamp"))
        if pts is None:
            raise ValueError("Unmeasurable PTS. Cannot claim coverage.")
        result.append((pts, pts * tb, frame))
    if not result:
        raise ValueError("Stream has no decoded frames.")
    return result


def intervals(rows, field, minimum=0.0):
    groups = []
    for r in rows:
        if not r[field]:
            continue
        a, b = r["t"], r["end"]
        if groups and abs(groups[-1][1] - a) < 0.000005:
            groups[-1][1] = b
        else:
            groups.append([a, b])
    return [g for g in groups if g[1] - g[0] >= minimum - 0.000005]


def check_timing(pts_seconds, durations, typical, tolerance):
    issues = []
    for i in range(1, len(pts_seconds)):
        delta = pts_seconds[i] - pts_seconds[i - 1]
        expected = durations[i - 1]
        if delta <= 0:
            kind = "nonascending"
        elif expected and delta - expected > tolerance:
            kind = "gap"
        elif expected and expected - delta > tolerance:
            kind = "overlap"
        elif typical and delta > 1.55 * typical + tolerance:
            kind = "long_hold_or_VFR"
        else:
            continue
        issues.append({"before_index": i, "kind": kind, "delta_s": six(delta),
                       "previous_s": six(pts_seconds[i - 1]), "next_s": six(pts_seconds[i]),
                       "duration_s": six(expected) if expected else None})
    return issues


def detect_edges(scores, differences):
    # Two equal jumps into and out of a one-frame insert may give a zero
    # second scene score. Keep the raw adjacent-frame change independently.
    edges = []
    for i, (score, d) in enumerate(zip(scores, differences)):
        if not i:
            continue
        nearby = differences[max(1, i - 5):i] + differences[i + 1:i + 6]
        floor = stats.median(nearby) if nearby else 0
        if score >= 6 or d >= 34 or (d >= 9 and d > 2.7 * floor):
            edges.append(i)
    return edges


def span_check(stream, start, end, tolerance):
    if "start_time" not in stream or "duration" not in stream:
        return {"declared_s": None, "outside_tolerance": None}
    a = float(stream["start_time"])
    b = a + float(stream["duration"])
    return {"declared_s": [six(a), six(b)], "start_error_s": six(start-a),
            "end_error_s": six(end-b), "outside_tolerance": max(abs(start-a), abs(end-b)) > tolerance}


def video_analysis(stream, frames, measured):
    original = decoded_times(stream, frames)
    if len(measured) != len(original):
        raise ValueError("FFprobe and FFmpeg disagree about video frame count.")
    tb = float(Fraction(stream["time_base"]))
    t = [x[1] for x in original]
    dt = [b - a for a, b in zip(t, t[1:]) if b > a]
    durations = [x[2].get("duration", 0) * tb for x in original]
    typical = stats.median(dt) if dt else durations[0]
    if typical <= 0:
        raise ValueError("Could not determine video duration.")
    timing = check_timing(t, durations, typical, max(0.00001, 1.05*tb))
    diffs = [max(r["YDIF"], (r["UDIF"] + r["VDIF"]) * 0.5) for r in measured]
    edges = detect_edges([r["score"] for r in measured], diffs)
    cues = set(edges)
    rows = []
    for i, (r, (pts, seconds, meta)) in enumerate(zip(measured, original)):
        if r["pts"] != pts:
            raise ValueError(f"Frame {i} timestamp mismatch. Check time base or decoding.")
        next_t = t[i+1] if i+1 < len(t) else seconds+typical
        end = seconds + durations[i] if durations[i] else next_t
        rows.append({"frame": i, "pts": pts, "t": six(seconds), "end": six(end),
                     "avg_y": r["YAVG"], "luma_delta": r["YDIF"], "delta": six(diffs[i]),
                     "scene_score": r["score"], "edge": int(i in cues),
                     "black": int(r["YHIGH"] <= 22 and r["YAVG"] <= 22),
                     "static": int(bool(i) and diffs[i] <= 0.38)})
    end = rows[-1]["end"]
    declared = int(stream["nb_frames"]) if "nb_frames" in stream else None
    info = {"stream": stream["index"], "time_base": stream["time_base"],
            "first_s": rows[0]["t"], "end_s": end, "frames": len(rows),
            "declared_frames": declared, "declared_frames_match": declared == len(rows) if declared else None,
            "checked_pts_pairs": len(rows), "estimated_pts": sum("pts" not in m for _, _, m in original),
            "end_estimated": not bool(durations[-1]), "median_interval_s": six(typical),
            "timing_flags": timing, "bounds": span_check(stream, t[0], end, typical*0.55),
            "black_s": intervals(rows, "black"), "still_s": intervals(rows, "static", 0.25),
            "edge_frames": edges, "edge_s": [rows[i]["t"] for i in edges],
            "close_edge_pairs": [[a,b] for a,b in zip(edges, edges[1:]) if 0 < t[b]-t[a] <= 0.55]}
    return rows, info


def db(value):
    if value == -math.inf:
        return -180.0
    if not math.isfinite(value):
        raise ValueError("Audio contains invalid levels.")
    return round(max(-180.0, value), 2)


def audio_analysis(stream, frames, measured):
    original = decoded_times(stream, frames)
    rate = int(stream["sample_rate"])
    tb = float(Fraction(stream["time_base"]))
    source_t = [x[1] for x in original]
    samples = [x[2]["nb_samples"] for x in original]
    gaps = check_timing(source_t, [n/rate for n in samples], None, 1.05*max(tb, 1/rate))
    rows, levels = [], []
    for i, r in enumerate(measured):
        size = int(r["Number_of_samples"])
        t = r["pts"] / rate
        rms = db(r["RMS_level"])
        rise = rms - stats.median(levels[-4:]) if levels else 0.0
        levels.append(rms)
        rows.append({"bin": i, "pts_samples": r["pts"], "t": six(t),
                     "end": six(t + size / rate), "samples": size, "rms_dbfs": rms,
                     "peak_dbfs": db(r["Peak_level"]), "quiet": int(rms <= -50),
                     "rise_db": round(rise, 2), "onset": 0})
    hits = []
    for r in rows:
        if r["rise_db"] >= 7 and r["rms_dbfs"] > -36 and (not hits or r["t"]-hits[-1] >= 0.095):
            hits.append(r["t"])
            r["onset"] = 1
    count = sum(r["samples"] for r in rows)
    if count != sum(samples):
        raise ValueError("FFprobe and FFmpeg disagree about decoded sample count.")
    a, b = source_t[0], source_t[-1] + samples[-1]/rate
    bins_gap = check_timing([r["t"] for r in rows], [r["samples"]/rate for r in rows],
                            None, 1.1*max(tb, 1/rate) + 0.000002)
    info = {"stream": stream["index"], "rate": rate, "first_s": six(a), "end_s": six(b),
            "samples_per_channel": count, "measured_audio_s": six(count/rate),
            "source_frames": len(samples), "bins": len(rows), "source_timing_flags": gaps,
            "estimated_pts": sum("pts" not in m for _, _, m in original),
            "bin_timing_flags": bins_gap, "bounds": span_check(stream, a, b, 0.025),
            "bin_origin_error_s": six(rows[0]["t"]-a), "bin_tail_error_s": six(rows[-1]["end"]-b),
            "quiet_s": intervals(rows, "quiet", 0.2), "rise_s": hits}
    return rows, info


def human(report):
    v, a = report["video"], report["audio"]
    def compact(numbers):
        return ", ".join(f"{n:.3f}" for n in numbers[:32]) + (" …" if len(numbers)>32 else "") or "none"
    def ranges(values):
        return ", ".join(f"{a:.3f}–{b:.3f}" for a,b in values[:20]) + (" …" if len(values)>20 else "") or "none"
    lines = [f"# Structural check of {report['filename']}", "",
             "**" + ("Inspect before relying on this pass" if report["warnings"] else "Decode and timing checks passed") + "**",
             "", *["- " + x for x in report["warnings"]], "",
             f"Picture covers {v['first_s']:.6f} to {v['end_s']:.6f} s. "
             f"Both decoders returned {v['frames']} frames with matching PTS. "
             f"The container reports {v['declared_frames'] or 'an unknown number of'} frames.",
             f"Found {len(v['timing_flags'])} candidate timing issues and {len(v['edge_frames'])} large changes. "
             f"First change times in seconds are {compact(v['edge_s'])}.",
             f"Near-black intervals in seconds were {ranges(v['black_s'])}. "
             f"Low-motion intervals of at least 250 ms were {ranges(v['still_s'])}.", ""]
    if a:
        lines += [f"Audio covers {a['first_s']:.6f} to {a['end_s']:.6f} s. "
                  f"Measured {a['samples_per_channel']} samples per channel at {a['rate']} Hz over {a['bins']} bins. "
                  f"Audio ends {a['end_s']-v['end_s']:+.6f} s relative to the last picture.",
                  f"Found {len(a['source_timing_flags'])} source timing flags. "
                  f"Quiet spans of at least 200 ms in seconds were {ranges(a['quiet_s'])}. "
                  f"First energy rises in seconds were {compact(a['rise_s'])}.", ""]
    else:
        lines += ["No audio stream. A silent soundtrack and a missing track are separate cases.", ""]
    lines += ["## Inspect next", "",
              "Open the original from first frame to last with sound. Check each marked frame and its immediate neighbors. "
              "Review both sides of close edge pairs at reduced speed. Describe each shot, carry, cue and readable hold. "
              "Check unmarked spans too. Match by events before comparing cuts.",
              "", "The CSV files use absolute presentation times in seconds and exclusive ends. "
              "Frame indices start at zero. The JSON file includes all flags and both time bases where applicable. "
              "This pass cannot identify speech, brands, creative intent, rights or matching quality. "
              "Fast movement can trigger an edge. A small or smooth change can escape detection."]
    return "\n".join(lines) + "\n"


def write_csv(path, rows):
    with path.open("x", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def review_rows(rows, audio):
    # Split on bright changes and at least twice per second. Never skip low-motion holds.
    starts = [0]
    for i, row in enumerate(rows[1:], start=1):
        if int(row["edge"]) or float(row["t"]) - float(rows[starts[-1]]["t"]) >= 0.499999:
            starts.append(i)
    result = []
    for a,b in zip(starts, starts[1:] + [len(rows)]):
        start = float(rows[a]["t"])
        end = float(rows[b-1]["end"])
        strongest = max(rows[a:b], key=lambda r: float(r["delta"]))
        result.append({"first_frame": a, "last_frame": b-1, "start_s": start, "end_s": end,
                       "largest_change_frame": int(strongest["frame"]),
                       "starts_on_flag": int(rows[a]["edge"]),
                       "rise_cues_s": " ".join(f"{n:.3f}" for n in audio["rise_s"] if start <= n < end) if audio else "",
                       "seen": "", "heard": "", "match_or_action": ""})
    return result


def label_path(label):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,70}", label):
        raise ValueError("Use a short output label with letters, digits, hyphens or underscores.")
    out = HERE / label
    if out.resolve().parent != HERE:
        raise ValueError("Use a local result folder next to this script.")
    return out


def check_log(template, notes):
    if len(template) != len(notes):
        raise ValueError(f"Expected {len(template)} intervals, found {len(notes)}.")
    fields = ("seen", "heard", "match_or_action")
    pending = []
    for index, (expected, actual) in enumerate(zip(template, notes), start=1):
        def changed(key):
            v = expected[key]
            if isinstance(v, (int, float)):
                return float(actual.get(key, "nan")) != v
            return str(v) != str(actual.get(key))
        if any(changed(k) for k in expected if k not in fields):
            raise ValueError(f"Interval {index} moved or its fixed evidence changed.")
        if any(not (actual.get(k) or "").strip() for k in fields):
            pending.append(index)
    return pending


def verify(label):
    out = label_path(label)
    report = json.loads((out / "summary.json").read_text(encoding="utf-8"))
    with (out / "frames.csv").open(encoding="utf-8-sig", newline="") as f:
        frames = list(csv.DictReader(f))
    if len(frames) != report["video"]["frames"] or any(int(r["frame"]) != i for i,r in enumerate(frames)):
        raise ValueError("Frame ledger is incomplete or out of order.")
    def validate_clock(rows, spec, key):
        if not rows or len(rows) != spec[key]:
            raise ValueError("Incomplete time series: " + key)
        cursor = spec["first_s"]
        for item in rows:
            start, end = float(item["t"]), float(item["end"])
            if not (math.isfinite(start) and math.isfinite(end) and end > start):
                raise ValueError("Invalid interval: " + key)
            if abs(start - cursor) > 0.000002:
                raise ValueError("Timing gap or overlap: " + key)
            cursor = end
        if abs(cursor - spec["end_s"]) > 0.000002:
            raise ValueError("Missing tail: " + key)
    validate_clock(frames, report["video"], "frames")
    if report["audio"]:
        with (out / "audio.csv").open(encoding="utf-8-sig", newline="") as f:
            bins = list(csv.DictReader(f))
        validate_clock(bins, report["audio"], "bins")
        if any(int(row["bin"]) != i for i,row in enumerate(bins)) or sum(int(row["samples"]) for row in bins) != report["audio"]["samples_per_channel"]:
            raise ValueError("Audio order or sample count changed.")
    with (out / "watch.csv").open(encoding="utf-8-sig", newline="") as f:
        notes = list(csv.DictReader(f))
    pending = check_log(review_rows(frames, report["audio"]), notes)
    print(f"{len(notes)-len(pending)} of {len(notes)} interval notes filled. "
          f"{len(report['warnings'])} technical warnings. Text completeness cannot prove viewing.")
    if pending:
        print("First outstanding intervals:", *pending[:12])
    return 2 if pending or report["warnings"] else 0


def analyze(path, label):
    if path.suffix.lower() not in EXTENSIONS or str(path).startswith(("\\\\", "//")):
        raise ValueError("Use a local MP4, MOV, MKV, WebM, AVI, MXF or M4V.")
    path = path.resolve(strict=True)
    if not path.is_file() or str(path).startswith(("\\\\", "//")) or path.suffix.lower() not in EXTENSIONS:
        raise ValueError("Local video file required.")
    out = label_path(label)
    if out.exists():
        raise ValueError("Label already exists. Pick a fresh label to preserve prior evidence.")
    stat = path.stat()
    with path.open("rb") as f:
        digest = hashlib.file_digest(f, "sha256").hexdigest()
    videos, audios, frames = inspect(path)
    vm = measure(path, videos[0], "scale=192:-2:flags=area:out_range=tv,format=yuv444p,"
                                  "signalstats,scdet,metadata=mode=print:file=-")
    vr, v = video_analysis(videos[0], frames, vm)
    warnings = []
    if v["timing_flags"] or v["estimated_pts"] or v["end_estimated"]:
        warnings.append("Inspect video PTS, frame intervals and any estimated end.")
    if v["declared_frames_match"] is False or v["bounds"]["outside_tolerance"]:
        warnings.append("Video count or bounds differ from the container.")
    if len(videos)>1 or len(audios)>1:
        warnings.append("Only the first video and first audio stream were measured. Other streams remain unchecked.")
    a = None
    if audios:
        n = round(int(audios[0]["sample_rate"])*0.02)
        am = measure(path, audios[0], f"asetnsamples=n={n}:p=0,astats=metadata=1:reset=1:"
                                      "measure_perchannel=none:measure_overall=Number_of_samples+RMS_level+"
                                      "Peak_level,ametadata=mode=print:file=-")
        ar, a = audio_analysis(audios[0], frames, am)
        if (a["source_timing_flags"] or a["bin_timing_flags"] or a["estimated_pts"]
                or a["bounds"]["outside_tolerance"]
                or max(abs(a["bin_origin_error_s"]), abs(a["bin_tail_error_s"])) > 0.001):
            warnings.append("Audio timestamps or bounds need checking. A bin could straddle a discontinuity.")
        if max(abs(a["first_s"]-v["first_s"]), abs(a["end_s"]-v["end_s"])) > max(0.025,v["median_interval_s"]):
            warnings.append("Inspect audio and video head or tail offsets.")
    else:
        warnings.append("Missing audio stream. Confirm intent.")
    if stat.st_size != path.stat().st_size or stat.st_mtime_ns != path.stat().st_mtime_ns:
        raise ValueError("Input changed during measurement. Retry after the export finishes.")
    report = {"schema": 1, "filename": path.name, "sha256": digest, "warnings": warnings,
              "video": v, "audio": a, "ffmpeg": run("ffmpeg", "-version").splitlines()[0]}
    out.mkdir()
    write_csv(out / "frames.csv", vr)
    write_csv(out / "watch.csv", review_rows(vr, a))
    if a:
        write_csv(out / "audio.csv", ar)
    (out / "summary.json").write_text(json.dumps(report, ensure_ascii=False, allow_nan=False,
                                               indent=2) + "\n", encoding="utf-8")
    (out / "review.md").write_text(human(report), encoding="utf-8")
    print(f"{out} | {len(vr)} frames | {len(ar) if a else 0} audio bins | {len(warnings)} warnings")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, nargs="?", help="Path to an existing local film")
    parser.add_argument("label", nargs="?", help="New result folder under the script directory")
    parser.add_argument("--check", metavar="LABEL", help="Check the completeness of an existing watch.csv")
    args = parser.parse_args()
    try:
        if args.check:
            sys.exit(verify(args.check))
        if not args.file or not args.label:
            parser.error("Provide FILE LABEL or --check LABEL.")
        result = analyze(args.file, args.label)
    except (OSError, KeyError, ValueError, IndexError, RuntimeError) as exc:
        sys.exit(f"Unable to verify the film. {exc}")
    sys.exit(2 if result["warnings"] else 0)
