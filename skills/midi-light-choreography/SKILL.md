---
name: midi-light-choreography
description: Design and preview a music-synchronized light show from a MIDI and a mapped scene of pixels or lighting fixtures. Use for musical phrasing, verse/chorus structure, color themes, prop orchestration, recording alignment, model previews, and sequence revisions; deploy only within the user's requested scope.
---

# MIDI Light Choreography

Turn musical structure and the audience's view of a light scene into a directed
show. The reusable outputs are a scene map, recording alignment, musical cue
plan, choreography source, and a preview generated from the same light frames
as the export. Preserve an existing approved show as the starting point when
the user asks for a revision.

## Establish the inputs

- Inspect available project assets before asking for missing details: MIDI,
  recording, scene geometry, pixel/fixture routing, previous previews and
  current deployment settings. A drawing can establish layout; mark inferred
  dimensions and wiring as estimates rather than verified hardware facts.
- A MIDI supports note-level choreography. To verify alignment with a particular
  performance and preview its sound, use that recording too. Track names,
  programs, and note lengths are evidence about the score, not guarantees about
  the recording's instrumentation or audible releases.
- If music inputs are missing, help locate the exact recording version and a
  suitable MIDI arrangement. Read the acquisition notes in
  [musical-direction.md](references/musical-direction.md). Inspect an actual
  candidate file before claiming it is usable; a listing alone is not validation.
- Use the existing scene format if it is adequate. For a new addressable-pixel
  scene, read [scene-contract.md](references/scene-contract.md); the example and
  validator provide a portable starting point. Other fixture types can use an
  explicit adapter without being forced into an RGB-pixel schema.
- Capture a creative brief from the user's request and project context: theme,
  preferred/avoided colors, accents, section-specific palettes, desired mood,
  motion preferences, and when large color changes should happen. Keep explicit
  exclusions intact in flashes, glitter, backgrounds, and transitions too. Use
  judgment for unspecified choices; ask only when a missing preference matters.

## Plan the music and the scene together

Read [musical-direction.md](references/musical-direction.md) when designing or
reworking choreography. Identify phrase entrances, pickups, releases, texture
changes, and recurring motifs. Assign foreground attention across props and
groups as the arrangement develops; instrument-to-prop relationships can change
across phrases. Let the arrangement support quieter passages as well as climaxes.

Recognize candidate verse, chorus/refrain, bridge, intro, and outro sections from
user labels, score markers, repeated musical material, and arrangement/recording
evidence. Record times, evidence, recurrence, and confidence. MIDI analysis does
not supply a guaranteed chorus label; use A/B/reprise labels for ambiguous or
instrumental forms. Map palette changes to the supported section entrances and
creative brief. Recurring sections can regain a recognizable palette/motif with
variation rather than receiving unrelated colors each time.

Extract notes and tempo/signature changes with `scripts/analyze_midi.py` when
useful. It needs `mido`; an existing project vendor directory can be supplied
with `--module-path`. Keep the full tempo map. Do not assume one BPM, 4/4, one
instrument per track, or one note per chord gesture.

Keep three clocks distinct: MIDI seconds, recording seconds, and preview elapsed
seconds. Verify MIDI-to-recording alignment at several recognizable entrances;
use piecewise anchors if they drift. Label preview timestamps explicitly and
interpret feedback in the clock the user names. Do not silently treat a clip's
0:34 as recording 0:34.
For explicit alignment anchors, `scripts/map_timing.py` validates both clocks
and maps MIDI/recording/preview seconds without silently extrapolating. Retain
anchor evidence and confidence; a valid time map does not prove musical alignment.

Record the plan in a cue table or editable data: cue time, musical evidence,
foreground group, visual motif, palette, transition, and release behavior. Choose
colors for visible contrast and scene readability. Carry recognizable ideas
through repetitions with changes in direction, pairing, coverage, or intensity.
Specific palettes, spirals, candy canes, pulse lengths, and brightness values
from a previous show are preferences to reuse when relevant, not universal rules.

For a wide or spread-out scene, offer the optional **large-yard** motion profile.
Read [large-yard-motion.md](references/large-yard-motion.md) when requested or
when the audience cannot comfortably follow independent activity across the
scene. It combines rhythmic whole-prop groups, object sweeps and a detailed
centerpiece. Preserve the song's energy; spatial clarity does not require slowing
every gesture. Treat this as a creative option, not a default for every scene.

## Compile, preview, and revise

Use an existing renderer/player/exporter where practical. Compile one timeline
to the actual light frames; use those frames for the preview and live export.
Keep hardware master brightness/current limits separate from artistic intensity.
Retain fixture routing and unused-address masks during revisions.

For a new concept, a representative short passage can establish the visual
language before expanding. Respect the duration the user requests and build on
already accepted sections. Keep revisions reproducible and versioned; avoid
copying an old short-demo ending into the middle of a longer musical phrase.
When continuing an approved show, protect earlier state as well as the source
files: new inherited attributes/helpers can change old rendering behavior.
Declare the permitted join/ending changes and compare all preserved frames and
audio samples. For a complete ending, include the recording's actual decay and
derive timing from decoded audio length, rather than an old clip constant.

Read [validation-and-playback.md](references/validation-and-playback.md) for
timing audits, encoded-preview checks, export adapters, and live playback.
Check real exported frames at boundaries, note attacks, releases, sparse props,
and the repeat. Future-note interpolation can create unintended anticipation;
background painting can erase an intended accent. Distinguish those observable
behaviors from deliberate artistic overlap or anticipation.

After an extension, inspect the join and any affected releases. For a requested
whole-show continuity audit or review-and-repair pass, use `$light-show-review`
when installed. It provides a focused second pass over completed output. Retain
the checks here when that companion is unavailable; it is not a dependency for
designing a show.

When showing results, explain the musical idea and changed behavior, provide the
preview, and state relevant uncertainty. If direct listening or viewing is
unavailable, describe the frame/MIDI/waveform checks actually performed.

## Live changes

Designing or previewing a show does not itself authorize changing live lights.
When deployment/restart is requested or already authorized for this work,
complete it without asking for redundant confirmation. Preserve unrelated audio,
brightness, schedules, networking, and controller configuration. Back up replaced
files, check the installed assets and routing, then verify audio and controllers
through a repeat. Stop or roll back a failed installation; do not keep blindly
restarting or reconfiguring hardware.
