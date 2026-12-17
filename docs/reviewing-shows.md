# Review and repair a show

Use [`light-show-review`](../skills/light-show-review/SKILL.md) to inspect a
finished preview after an extension or before a requested deployment. The
choreography skill remains responsible for authoring and its normal validation;
this companion makes reviewing completed output a separate, focused pass.

## What to provide

Supply the approved preview, exact recording excerpt, MIDI or other score/event
source, musical cue plan, scene/routing map, compiled frames, renderer source,
and creative preferences where available. Identify the accepted version and
name the clock used for feedback. Review clips start at zero even when their
on-screen clock shows a later position in the full preview.

The reviewer reuses your renderer and formats. It is not an automatic song-to-
sequence engine, a new player, or a universal xLights/FPP decoder. Missing source
or frame access limits what can be verified or repaired and should be reported.

## Two modes

| Request | Result |
| --- | --- |
| “Review the show for discontinuities.” | Findings with timestamps, evidence, confidence, and suggested corrections. Approved assets stay unchanged. |
| “Review and repair the show.” | A new revision correcting confirmed defects, a new preview, and checks of the repair and preserved intervals. |

Both modes distinguish confirmed defects from uncertain candidates and artistic
suggestions. Deployment is a separate action within the user's authorized scope.

```text
Use $light-show-review to review and repair this full show. Check early color
changes, lost held notes, unexpected resets, and timing drift. Preserve deliberate
overlaps and approved visual ideas. Make a separate corrected preview, inspect
the encoded handoffs, and compare every unaffected frame and audio sample.
```

## What the pass checks

- Supported musical entrances and releases, recording alignment across the song,
  and each transition between authored sections.
- A held note surviving a section boundary, distinct repeated attacks, and
  foreground gestures remaining visible after backgrounds are drawn.
- Sudden resets, unintended darkness, coverage drops, palette flicker, premature
  motion toward a future note, and effects ending with an old excerpt length.
- Final ensemble accents, lead releases, accompaniment/reverb decay, and the
  last-to-first transition when a loop is intended.
- Actual compiled and encoded output, address masks, audio/video correspondence,
  and exact preservation of unaffected source intervals after a repair.

An overlap is not automatically an error. A background color can change under a
held gold lead; an outside-in wave can intentionally reach the center later.
Repairs should preserve those choices when supported by the accepted plan.

## Original handoff example

The included synthetic fixture has a lead starting at 1.60 seconds and ending
at 2.32, while the foreground changes at 2.00. A renderer that selects only
notes starting at or after 2.00 could lose that lead's remaining 0.32 seconds.

Run the candidate scanner from the repository root:

```sh
python3 skills/light-show-review/scripts/find_crossing_notes.py \
  skills/light-show-review/assets/handoff-example.json
```

It identifies `held-lead` crossing the first boundary and reports release frame
58 at 25 fps. The incoming note at exactly 2.00 is not a carried note; neither
is the next lead starting on the 2.80 boundary. The
[input reference](../skills/light-show-review/references/handoff-input.md)
explains normalization to full-preview time and output semantics.

The reviewer must then inspect actual frames: did the outgoing gesture disappear,
was foreground intentionally handed to another prop, and does the recording
support the encoded note's release? The scanner finds candidates only. It does
not inspect frames, recognize song sections, or perform repairs. The skill guides
a coding agent through the project-specific investigation and correction.

## Evidence after a correction

A useful result identifies what changed, where it changed, the old/new revision,
and any remaining uncertainty. It includes before/after handoff evidence,
preserved-region comparison, encoded preview checks, and whether live playback
changed. Repairs stop when verified; unresolved artistic intent is reported
without repeatedly changing timing to chase an arbitrary numerical optimum.

Waveform checks and metadata do not constitute direct listening. MIDI durations
can differ from audible sustain, and a correctly aligned file does not establish
FM or speaker latency. Record the scope actually observed.
