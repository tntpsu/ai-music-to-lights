# Preview, audit, and playback

## One timeline, one frame source

Keep the musical plan separate from geometry and export adapters. A useful
pipeline is score events → recording-aligned cues → scene effects → light
frames → model/export. Generate the model from those light frames rather than
a separately animated approximation. Preserve a cue list and source/config/
asset hashes so a preview can be matched to an installed sequence.

Use the backend's native format where appropriate: an existing xLights/FPP
workflow, an existing DDP player, or another supported engine. Verify the
adapter's format/version; do not replace a working player merely to match the
garden implementation. This skill provides design guidance and input helpers,
not a universal renderer or ready-made hardware driver.

## Continuing an approved show

Capture the accepted sequence/audio and identify the exact region that may
change: normally the new passage plus the old excerpt's temporary ending. Remove
the lighting close and audio fade together. Keep other accepted timing, geometry,
color choices, and hardware patch intact. State the permitted difference window
in preview time and actual frame/sample indices.

Prefer separate state for an extension, using composition or a distinct namespace.
In inherited renderers, assigning a new `piano` attribute or overriding a helper
can silently change earlier sections through dynamic dispatch. Source files
looking unchanged does not prove old behavior is preserved. Where preservation
is required, compare every frame/sample in the unchanged region against the
accepted export, rather than checking a few convenient timestamps.

Derive frame count, audio sample count, preview clocks, and export metadata from
the actual revision duration. Inspect any player's fixed-duration assertions and
loop arithmetic before installing a longer sequence. If the player still accepts
only an earlier clip length, keep the new export labeled preview-only until that
adapter is updated and verified; do not assume replacement assets alone suffice.
Use integer sample/frame counts for loop wrap arithmetic; seconds are display
values. For a duration containing a fractional second, check that the final
sample wraps to frame zero without a duplicated or skipped boundary frame.

## Completing the recording

Retain the agreed excerpt start unless the user asks to include an omitted intro.
Use the decoded PCM sample count to include the recording through its actual end;
container duration can include encoder delay/padding. Distinguish the last MIDI
event, last musical note release, final ensemble accent, and the recording's
reverb/accompaniment tail. Hold the intended final lead gesture through its
release before reducing coverage. Let recording dynamics inform a quieter
afterglow instead of applying a short-demo fade to a sustained ending.

When audio and video/export require a common frame boundary, retain all source
samples, round the frame count up, and add only the necessary silence padding.
Record the padding sample count and the source's true endpoint. A decoded tail
may contain a few least-significant bits of codec noise instead of literal zeros;
measure its level before deciding whether a tiny edge treatment is needed. Do
not truncate audible decay simply to make an exact-zero assertion pass.

## Offline checks proportional to the change

Validate pixel/channel bounds, duplicate ownership, total counts, inactive
addresses, and unchanged routing. `scripts/validate_scene.py` checks the portable
RGB schema. In the actual renderer, check every frame's size, channel range,
and unused-address black mask. Check packet/file addressing at controller
boundaries as well as the first/last frame.

For timing revisions, sample the exact frame before an onset, its first active
frame, and the release. Confirm that an intended note survives later drawing.
Look at the whole export to catch stale short-draft endings, unintended palette
turns, neglected props, early cadence cutoffs, and repetition without development.
Compare unaffected intervals byte-for-byte when preservation is part of scope.

When changing the bundled input helpers, run `scripts/test_helpers.py` in an
environment with `mido` (or supply its `--module-path`). It generates small MIDI
fixtures with tempo changes outside the first track, overlapping same-pitch
notes, velocity-zero releases, pedal data, and malformed note endings; it also
checks rejection of broken scene mappings. These are input-helper checks, not
an end-to-end proof of a particular renderer or hardware driver.
The timing tests also cover changing offsets, endpoint interpolation, nonmonotone
anchors, and rejection of unmeasured extrapolation.

For the encoded preview, verify duration, frame rate/count, stream starts, a
complete error-free decode, and audio correspondence to the intended excerpt.
Compare lossy audio using correlation/lag rather than an exact PCM hash. Inspect
encoded frames at important handoffs as well as source images. Use available
audio/video perception tools as needed and report their actual scope. Metadata
and waveform checks alone are not a listening review.

## Musical repeats

File synchronization does not make an arbitrary excerpt cut musical. Prefer a
chosen phrase boundary, a composed transition, or a deliberate ending/restart.
Describe a short fade/dark pause honestly and apply it consistently to soundtrack
and scene. A fade does not turn a mid-phrase cut into a natural cadence. Check
last-to-first frames and audio samples; zero sample step reduces discontinuity
but does not prove an inaudible or musically seamless splice.

## Authorized deployment

Resolve relevant current state from the deployment: controller identities,
protocol/firmware, patch, active sequence, brightness/current limits, audio
sink/volume, schedule, and player lifecycle. Back up replaced files and retain
a usable rollback. Stage and verify assets before switching the active version.

Use one shared clock for audio and frames. The actual audio output's consumed
sample position is preferable when the backend exposes a reliable counter.
Wall-clock starts or separate per-loop restarts can drift. Validate any hardware
counter's units, owner, wrap/reset behavior, and sampling semantics on the
installed backend. Do not continue on a different clock after an audio failure.

The garden's native FFmpeg/aplay player illustrates a backend-specific pitfall:
subtracting `/proc/asound` application pointer and delay produced backward
estimates because those fields could update at different instants. Its corrected
adapter reads ALSA `hw_ptr`, verifies sink ownership, handles the declared ALSA
boundary, and rejects genuine resets. This is a tested local solution, not a
rule to use Linux `/proc` on every backend. Keep native audio streaming independent
of expensive rendering or controller health requests.

After a requested install/restart, verify installed hashes, live audio progress,
controller output, shared-clock frame selection, and a repeat without an
unexpected restart. Distinguish checked file alignment from unmeasured FM or
speaker/receiver delay. Preserve unrelated schedules, audio levels, brightness,
networking, and hardware settings. Roll back a failed update and report the
concrete failure; do not blindly retry or infer permission for network changes.

## Report results

Give the musical idea, preview link, duration/excerpt clocks, changed behavior,
and meaningful validation. State whether the live show changed. An audit should
separate confirmed rendering/timing behavior from artistic recommendations.
Do not present instrumentation guesses or inferred geometry as verified facts.
