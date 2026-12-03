# Comparing two runs and attributing the difference

Use this file when you compare two measurements (before and after, A and B, two
settings) and want to say what caused the difference. The ladder in SKILL.md
says how strong one claim is. This file says when a difference may carry a
cause at all.

## 1. Two layers: what changed, and why

Write the measured difference and its cause as two separate claims.

- **The difference is data.** "Power went from 1748 to 1577 mW" is true if the
  readings are true.
- **The cause is an inference.** "Lowering the stream fps saved power" is true
  only if nothing else that affects power changed between the runs.

Give a cause only for a pair that differs in one condition. If the pair differs
in more than one condition, report the difference and name every condition
that could explain it. Do not pick one.

## 2. List every condition that differs

Before you attribute anything, write down every difference between the two
runs. Common ones:

- the build or version, and what changed in it
- the input: resolution, bitrate, data size, load from other users
- time of day, room temperature, and the start state (a device that starts cold)
- interruptions in one run only (a pause, a reconnect, a reload)
- the tool version, and how it computes each column

Then mark each metric that a difference could move. A metric that only the
changed condition can move may carry a cause. A metric that two conditions can
move may not. Example: a page process can change with the build, so do not
credit its drop to a stream setting that also changed.

## 3. Summaries that one reading cannot move

- **Cut the warm-up.** Drop readings taken before the system settled, and
  readings from counters that lag (a battery gauge that has not ticked yet).
- **Use the median.** One background spike can move a mean far enough to hide
  a real 10 % change, or to invent one.
- **Check a second window.** Compute the same statistic on a second stretch
  that avoids the known disturbances (a pause, a late drift). Put a result in
  the headline only if both windows agree on its direction. Show both windows
  in the appendix.
- **Look at the readings, not only the summary.** "Lower in every reading" is
  a stronger claim than "lower median". Say which one you have.

## 4. Same unit before you compare

If the two runs differ in a base rate, convert before you judge. Example: a
stall of 100 ms at 20 fps is two frames, and a stall of 83 ms at 30 fps is 2.5
frames. The smaller number of milliseconds is the worse result. Convert to the
unit that the user experiences, or to a share of the total.

## 5. Thin samples

If a condition appears in only a few readings, its result is not a result.
Example: two readings, both in the warm-up.

- Mark the condition at every place it appears: the text, the summary, the
  tables, and the table rows. Write the count and "the long-run result cannot
  be told".
- Do not use it to support or refute a claim about the long run.

## 6. Measures that separate runs cannot compare

Some measures depend more on the start state and the surroundings than on the
change. Temperature is the usual case: two runs at different times of day
start at different temperatures, in different rooms.

- Do not credit a difference in such a measure to the change.
- To measure it, alternate the two settings in one session, on one device. Let
  each arm reach a plateau before you compare.
- You can still show the chart. Write on the chart that the two runs do not
  compare.

## 7. Events need their own cause

An event count (freezes, reloads, errors) often has a cause that is not the
change under test. Before you attribute it, find the readings where the events
cluster. Then check what else changed at those readings. Example: freezes
cluster where the received bitrate does not match the resolution, not where
the fps changed. If the data cannot tell, ask the owner of the source system
(the stream, the server, the network).

If several devices show the same event at the same time, the cause is the
shared source, not the device.

## 8. Numbers you can trace, corrections you announce

- Compute every number in the report with a script. Insert it into the page
  from that script, and make the build fail when a value is missing.
  Hand-typed numbers drift when the analysis changes.
- If a later analysis changes a number you already gave, say so in your next
  reply: "Correction: X, not Y, because Z." Do not replace it silently.
- If a person's notes and the recording disagree (a version, a setting), use
  the recording and ask the person to confirm.

## 9. Words that claim more than the data

Check each sentence of the conclusions for these:

- **Perception.** "Players will not notice" is not measured. Write the measured
  value: the worst second, the stall median, the freeze count.
- **Rounding toward a story.** "Nearly 3 °C" for exactly 3.0. Quote both values.
- **Absence from a weak probe.** "Loss was 0, so the network is not the cause."
  Zero loss does not cover delay, jitter, or the sender. Write "the data shows
  no network problem".

## Check before you publish

1. Does each cause sit on a pair that differs in one condition?
2. Is every other condition that differs listed?
3. Do both windows agree on each headline direction?
4. Is each thin sample marked at every place it appears?
5. Did the script produce every number?
