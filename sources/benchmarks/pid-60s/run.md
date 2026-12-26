# Run: pid-60s

Tests [explainroo](https://github.com/vincentsch/explainroo) together with
[video-director](https://github.com/win4r/video-director). The steps and columns are frozen since the
first run on 2026-12-25.

## Steps

1. Note the versions: explainroo (`npx --yes explainroo --version`), video-director's commit, and
   the model driving the agent. Run `npx --yes explainroo doctor --fetch` before the clock starts: since
   0.6.2 it also fetches a voice runtime of about 450 MB, beside the models. `EXPLAINROO_CACHE` puts all
   of it into a folder that can be deleted afterwards.
2. In an empty folder outside git, give the agent [brief.md](brief.md) as written. Time the run
   from the prompt to the final MP4. Three rules stand beside the brief, not in it: no key, no
   publishing, and a stop with one still of each scene before the whole film is rendered. A person or
   the agent that runs the test looks at the stills, and compares the curves with
   [pid.py](../../../tools/calc/pid.py).
3. Run both checks on the result. explainroo's needs the MP4 and the script: given the project folder,
   it checks only the script and the scenes, and says nothing about loudness or black frames.

   ```bash
   npx --yes explainroo check videos/<name>/out/video.mp4 --script videos/<name>/script.md --json
   ```

   ```bash
   python3 <video-director>/scripts/qa_video.py videos/<name>/out/video.mp4 --out qa/
   ```

4. Watch it once and give it a score from 1 to 10 against the brief's five points.
5. Add one row to [results.csv](results.csv), and a `history` line to both registry entries.

## Metrics

| Column | From | Meaning |
|---|---|---|
| `wall_minutes` | stopwatch | Prompt to final MP4, with the wait for the stills to be approved |
| `duration_s` | ffprobe | Length of the video |
| `black_frames` | explainroo check | Black or blank frames found |
| `frozen_spans` | explainroo check | Stretches where the picture stands still |
| `small_text` | explainroo check | Frames with text too small for a phone |
| `loudness_lufs` | explainroo check | Integrated loudness |
| `true_peak_dbtp` | explainroo check | True peak |
| `misheard_words` | explainroo check `--script` | Script words the speech model did not hear |
| `qa_issues` | qa_video.py without `--beats` | Lines with FAIL or WARN in its report |
| `score` | a person | 1–10 against the brief |

## What the first run showed

2026-12-25, explainroo 0.6.2 with video-director at `4ea7a14`, driven by Claude Opus 5.6 on Windows. The numbers are in
[results.csv](results.csv); the film itself is not in the wiki.

- **It works without help:** 13.2 minutes, 49 seconds of them waiting for the stills. The agent rendered the whole film four times, because
  it looked at its own film and then let a second agent judge it. No account, key or paid service was used.
- **The curves are computed.** The scene's code simulates a motor with a top speed of 418 rpm, a time constant of 0.263 s and a load that takes
  away 41.8 rpm. For P, P + I and P + I + D it stays within 0.07 rpm of `pid.py`, as long as its smoothing of the measured speed is taken out.
  `pid.py` has a delay but no such smoothing. With the smoothing of 0.15 s in, a second program written for this check agrees within 0.4 rpm.
  The curve of the first tuning step, where P is too high, swings nearly as far and as fast in both (94 to 143 rpm, against 93 to 146), but
  not in step: the film computes in steps of 1 ms, which is coarse for it.
- **That smoothing makes the film's point.** Without it this motor does not overshoot at all with the same gains, and D has nothing to damp.
  What a filter on the speed does to a loop stands on [the page on PID](../../../wiki/concepts/pid-control.md#common-mistakes).
- **explainroo's check passed with nothing to say; video-director's found more.** Its small spike at 30.67 s is real: the run begins
  again, and the number under the wheel jumps from 81 to 0 to 85 within a tenth of a second. The same jump at 38.33 s, from 119 to 0 to 76, it
  missed. Of its five "frozen" stretches only the first is one: for 2.3 s the wheel stands and waits for the voice. In the other four a curve is
  being drawn, and only then the picture stands, for 0.6 s: a thin line on a dark ground is too little movement for this check. With the film's
  plan (`--beats timeline.json`) it also fails one text, "PID controller", for a contrast of 6.6:1 where it wants 7:1.
- **Neither check sees what is wrong in the picture itself.** Somebody who looks at the stills finds it:
  - "overshoot 143" names the highest speed; the overshoot is 23 RPM.
  - The big letter I is a plain bar in the font Inter: its heading looks like a stripe beside "removes the error left over". Take a font whose I
    has feet.
  - The tuning scene does not say how far to back off. Its P falls from 3 to 0.12 V per RPM, 25 times less. This motor begins to swing without
    end at about 2.5, and with half of that, as our page on PID advises, it would rest at 115 RPM and not at 81 (computed).
  - explainroo mixes six pictures into one for motion blur. When a number changes among the six, both numbers stand on top of each other in that
    picture. `"motionBlur": false` in `video.json` leaves the blur out, says its documentation; it was not tried.
- **Scenes changed after the stills were approved,** by the agent's own review. Compare the model's code and the changed scenes again at the end.
