"""No media, network or disk writes. Python 3.11+ with -B."""
import unittest

import film_ledger as f


def toy_video(signal):
    stream = dict(index=0, time_base="1/30", start_time=0, duration=len(signal)/30,
                  nb_frames=len(signal))
    frames = [dict(stream_index=0, pts=i, duration=1) for i in range(len(signal))]
    changes = [0] + [abs(a-b) for a,b in zip(signal, signal[1:])]
    measures = [dict(pts=i, YAVG=y, YHIGH=y, YDIF=changes[i], UDIF=0, VDIF=0, score=0)
                for i,y in enumerate(signal)]
    return stream, frames, measures


class NumericTests(unittest.TestCase):
    def test_skipped_single_frame_with_two_equal_jumps(self):
        y = [72]*30
        y[13] = 196
        self.assertEqual(set(y[::6]), {72})  # 5 fps omits f13 entirely
        rows, info = f.video_analysis(*toy_video(y))
        self.assertEqual(info["edge_frames"], [13,14])
        self.assertEqual(info["close_edge_pairs"], [[13,14]])
        windows = f.review_rows(rows, None)
        self.assertTrue(any(w["first_frame"] == w["last_frame"] == 13 for w in windows))

    def test_no_false_cut_guarantee_for_tiny_change(self):
        y = [72]*60
        y[23] = 74
        rows, info = f.video_analysis(*toy_video(y))
        self.assertEqual(info["edge_frames"], [])
        self.assertEqual(rows[23]["delta"], 2)
        windows = f.review_rows(rows, None)
        self.assertEqual(windows[1]["largest_change_frame"], 23)
        self.assertEqual([i for w in windows for i in range(w["first_frame"],w["last_frame"]+1)], list(range(60)))

    def test_gaps_overlap_and_long_hold_are_distinct(self):
        flags = f.check_timing([0,.04,.12,.16,.16,.18,.26], [.04,.04,.04,.04,.04,.08,.04], .04,.0001)
        self.assertEqual([a["kind"] for a in flags], ["gap","nonascending","overlap","long_hold_or_VFR"])
        self.assertEqual(flags[0]["before_index"], 2)
        self.assertEqual(f.check_timing([0,.04,.08],[.04]*3,.04,.0001), [])

    def test_black_and_static_with_separate_entry_frame(self):
        _, info = f.video_analysis(*toy_video([75]*4+[16]*15+[80]))
        self.assertEqual(info["black_s"], [[.133333,.633333]])
        self.assertEqual(info["still_s"], [[.166667,.633333]])

    def test_mismatched_pts_or_missing_record_blocks(self):
        stream, frames, measures = toy_video([44]*10)
        with self.assertRaisesRegex(ValueError, "frame count"):
            f.video_analysis(stream, frames, measures[:-1])
        measures[4]["pts"] = 194
        with self.assertRaisesRegex(ValueError, "timestamp mismatch"):
            f.video_analysis(stream, frames, measures)

    def test_silence_onset_and_last_partial_bin(self):
        stream = dict(index=1, time_base="1/48000", sample_rate=48000)
        frames = [dict(stream_index=1, pts=i*960, nb_samples=n) for i,n in enumerate([960]*11+[275])]
        bins = [dict(pts=r["pts"],Number_of_samples=r["nb_samples"],
                     RMS_level=-float("inf") if i<10 else -23, Peak_level=-12) for i,r in enumerate(frames)]
        _, report = f.audio_analysis(stream, frames, bins)
        self.assertEqual(report["samples_per_channel"], 10835)
        self.assertEqual(report["rise_s"], [.2])
        self.assertEqual(report["quiet_s"], [[0,.2]])
        self.assertEqual(report["source_timing_flags"], [])
        frames[11]["pts"] += 480
        _, report = f.audio_analysis(stream, frames, bins)
        self.assertEqual(report["source_timing_flags"][0]["kind"], "gap")
        with self.assertRaisesRegex(ValueError, "sample count"):
            f.audio_analysis(stream, frames, bins[:-1])

    def test_watch_missing_note_or_reordered_interval_blocks(self):
        rows, _ = f.video_analysis(*toy_video([72]*33))
        windows = f.review_rows(rows, None)
        self.assertEqual(f.check_log(windows, windows), [1,2,3])
        filled = [dict(w,seen="a",heard="b",match_or_action="c") for w in windows]
        self.assertFalse(f.check_log(windows,filled))
        filled[1]["heard"] = " "
        self.assertEqual(f.check_log(windows,filled), [2])
        with self.assertRaisesRegex(ValueError, "Expected"):
            f.check_log(windows,filled[1:])
        with self.assertRaisesRegex(ValueError, "moved"):
            f.check_log(windows, list(reversed(filled)))

    def test_unsafe_output_or_web_address_rejected(self):
        with self.assertRaises(ValueError):
            f.label_path("../other")
        with self.assertRaises(ValueError):
            f.analyze(f.Path("https://example.invalid/not-a-video"),"trial")


if __name__ == "__main__":
    unittest.main(verbosity=2)
