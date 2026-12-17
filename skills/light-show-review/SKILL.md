---
name: light-show-review
description: Review an existing music-synchronized light show for discontinuities, early musical transitions, lost held notes, timing drift, and export defects. Use after an extension or for a full-show audit; repair confirmed defects in a new preview when requested.
---

# Light Show Review

Audit the finished light frames against musical intent and the actual recording.
Reuse the project's scene, timing map, creative brief, and renderer. This skill
can review an existing show independently of the tool that authored it.

## Select the scope

“Check” or “review” produces findings without changing approved assets. “Fix,”
“correct,” or “review and repair” authorizes a corrected local revision and
preview. Use existing authorization; do not ask again for routine repairs.
Review or repair does not itself authorize deploying to live lights.

Identify the exact accepted version and preserve its source, compiled frames,
soundtrack, routing, scene, and creative preferences. Record hashes or an
equivalent reproducible baseline. Write repairs and review artifacts separately.
Do not treat the author's prior validation as proof that a handoff is correct.

## Recover the clocks and evidence

Inspect the MIDI or other event source, recording, cue plan, light-frame format,
preview, and renderer. Distinguish MIDI time, original recording time, full-show
preview time, and a review clip's elapsed time. Label every finding's clock.
Derive duration and frame/sample counts from the actual assets.

Verify the recording map at clear entrances near the beginning, middle, and end,
and locally around suspicious transitions. Compare score events with the actual
performance. Repeated subdivisions can create false onset-correlation peaks;
quiet decay is not a reliable place to force a new alignment. Report uncertainty
and retain the last supported map when the tail supplies no better evidence.

Use listening and video inspection when available. Otherwise describe the MIDI,
waveform, frame, and metadata checks actually performed. Do not claim a listening
review or measured speaker/FM latency from file synchronization alone.

## Inspect musical and visual continuity

Build a boundary list from phrase/palette changes, foreground handoffs, excerpt
joins, final accents, releases, and loop wrap. Also examine the whole compiled
timeline for discontinuities outside the planned cue list.

- Inspect the frame before each entrance, its first active frame, and relevant
  held-note releases. Derive frame quantization from the export's frame rate;
  do not apply a universal timing tolerance to every show.
- At a handoff, identify notes already sounding before the boundary. Selecting
  only notes whose starts fall in the incoming section can silently drop a held
  lead. Compare its outgoing gesture before the join, through its release, and
  up to the next relevant attack. Read [handoff-input.md](references/handoff-input.md)
  to use `scripts/find_crossing_notes.py` for score-side candidates.
- Verify that later background layers do not erase intended accents, and that
  motion does not interpolate toward a future note before it plays. Check
  repeated-note articulation, pulse gaps, and dense props in the exported frames.
- Look for unintended resets, sudden coverage/brightness drops, palette flicker,
  neglected props, stale short-demo endings, and joins that restart an effect or
  soundtrack. A large change is a candidate to inspect, not automatically a bug.
- Distinguish the last ensemble attack, lead release, accompaniment release, and
  recording decay. Preserve supported held gestures and the audible tail. A
  tiny terminal blackout after near-silent decay can be appropriate.
- For an intended loop, examine the last-to-first light frames and soundtrack.
  A mathematically continuous sample edge does not prove a musical splice.

An intentional pickup, moving foreground, background color turn under a held
lead, or spatially delayed response may be part of the accepted choreography.
Use the cue plan, brief, recording, and observed result to distinguish these from
lost events. Missing intent is uncertainty, not permission to redesign the show.

## Report and repair

For each material finding, record its full-preview timestamp/range, observed
behavior, musical/frame evidence, affected props, confidence, and proposed fix.
Separate confirmed defects, uncertain candidates, and artistic suggestions.
Use short before/after clips when they make the issue easier to judge.

In repair mode, correct confirmed defects with the smallest useful change.
Declare the permitted difference interval in frame/sample indices, including
any necessary release or effect tail. Keep accepted palettes, motifs, geometry,
routing, master brightness/current limits, and unrelated audio unchanged.
Repair a dropped held gesture by carrying its state through the supported
release and blending its local handoff; moving every cue or stretching the whole
song is appropriate only when alignment evidence supports that larger change.

Recompile and render using the same light frames as the actual export. Verify
the reported defect before/after, inspect both edges of the repair interval, and
compare every preserved frame and audio sample against the baseline. Confirm
that the new note survives all later drawing layers. Recheck the changed output;
stop when the defect is resolved without new failures. If repeated attempts lack
supporting evidence, retain the last verified revision and report the unresolved
finding instead of repeatedly shifting timing or inventing new choreography.

Check duration, frame rate/count, stream starts, complete decode, soundtrack
correspondence, and encoded frames at important handoffs. For lossy audio, use
waveform correspondence/lag rather than byte equality; keep exact PCM checks
for unchanged source intervals. Validate address ownership, buffer sizes,
inactive-address masks, and the unchanged scene through the project's adapter.

Finish with findings/fixes, preview links, named clocks, meaningful validation,
remaining uncertainty, and whether live playback changed. A source-side candidate
scan alone must not be reported as a successful whole-show audit or repair.
