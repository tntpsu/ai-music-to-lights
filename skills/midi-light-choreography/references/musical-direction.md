# Musical direction and recording alignment

## Obtain usable music inputs

When the recording or MIDI is missing, help search before asking the user to
find everything themselves. Establish artist, album, and studio/live/cover/edit
version. A purchased downloadable recording and a MIDI arrangement are separate
inputs; a purchase does not usually supply both. The renderer needs a decodable
local audio file. A streaming URL or app-managed subscription download may not
provide one. Let the user know about a required purchase or sign-in without
silently substituting a different performance.

Look for a suitable MIDI through the source's normal download/export options.
Distinguish an actual MIDI from a sheet PDF, audio preview, or lighting sequence.
Parse downloaded candidates, inspect warnings, note coverage, tracks, full tempo
maps, and duration, then compare recognizable events with the chosen recording.
Separate instrumental parts are useful; reduced arrangements can omit voices.
Neither a similar duration nor a successful parse establishes musical fidelity.
Retain source/version information and hashes with the private project. Do not
redistribute third-party music or arrangements as part of the public package
without the applicable rights. Audio transcription or score conversion is a
fallback requiring verification, not an assumed capability of the input helpers.

## Recover musical intent

Build a phrase map before selecting effects. Useful evidence includes a lead
pickup, repeated motif, bass arrival, new piano register, brass entrance, cymbal
accent, thinning texture, cadence, and release. Tempo/signature data describe the
score; they do not automatically label phrases or the best scene-change point.
Section markers and automatic beat detection are candidates to check.

`analyze_midi.py` exports timed notes, tempo changes, signatures, programs,
channel/track summaries, and sustain-pedal events. Track indices, channels, and
programs are zero-based. Note-on velocity zero closes a note. Overlapping
same-pitch notes are paired FIFO within each track/channel. Durations are encoded
key durations; audible sustain, reverb, and pedal releases need interpretation.
Unclosed notes and unmatched releases are reported. Format 2 and SMPTE timing
are rejected rather than silently merged into a single show timeline.

From the skill folder:

```bash
python3 scripts/analyze_midi.py song.mid --out midi-analysis.json
# If mido is already vendored in the project:
python3 scripts/analyze_midi.py song.mid --out midi-analysis.json --module-path /path/to/vendor
```

Treat duplicate octaves/chords as a possible single gesture; retain distinct
repeated attacks. Percussion channel 9 is a conventional hint, not a guaranteed
instrument identity. Program and track labels can be incomplete or misleading.

## Recognize sections and recurrence

Use explicit user annotations and score markers as useful starting evidence,
then examine the surrounding phrases. Compare repeated melodic/rhythmic motifs,
harmonic movement where recoverable, phrase lengths, bass patterns, register,
and changes in active voices. Compare those candidates with the actual recording
when available. A repeated accompaniment or a louder passage alone does not
establish a chorus. Different MIDI arrangements can omit vocals or reorganize
the performance, so a plausible score label still needs recording alignment.

The bundled analyzer extracts events/markers; it does not implement an automatic
verse/chorus classifier. Section interpretation belongs to the musical analysis
and editable cue plan. Record each candidate's start/end, label, evidence,
confidence, and which earlier section it reprises. Keep user-supplied labels
distinct from inferred labels. Prefer A/B/reprise or "likely refrain" when a
verse/chorus label would overstate the evidence, especially for instrumentals.

Give recurring sections a recognizable visual identity: the return of a chorus
may restore its palette and motif, then broaden to more props or add allowed
accents. Develop later returns without making every repeated bar a new section.
Use supported musical entrances for large changes, including an intentional
pickup when appropriate. Preserve the preceding cadence and overlapping voices.

## Color and theme brief

Treat the user's appearance preferences as explicit design inputs. They may be
global, per section, or a change to one existing passage. Record them with the
project so future revisions can preserve them; a song-specific override need
not become a default for unrelated scenes. Example brief fields:

```yaml
theme: traditional Christmas, energetic
preferred_colors: [red, green]
accent_colors: [gold]
avoid_colors: [white, pale blue]
section_palettes:
  verse: [red, green]
  chorus: [red, gold]
  bridge: [deep blue, gold]
large_color_changes: major section entrances
recurring_sections: restore palette and motif, vary coverage
motion: keep candy canes; avoid bouncing height bands
```

These are creative-brief fields, not options accepted by `analyze_midi.py`.
Use only the fields the request needs. Themes can be traditional Christmas,
icy winter, Halloween, a team/brand palette, or a free-form mood. A theme guides
color, shape, motion, contrast, and pacing; explicit user colors/exclusions take
precedence over a theme's usual associations. Preserve section overrides and
avoid silently inserting a default white flash or rainbow effect.

Distinguish preferred colors from hard exclusions. If a requested palette makes
an effect difficult to read, try coverage, spatial separation, an allowed accent,
or a quieter background before changing the palette. Do not raise hardware
brightness to compensate without scope to do so. Inspect actual exported frames,
including blended transitions, to ensure excluded hues or default accents have
not reappeared. Show proposed section palettes in the cue plan/preview and let
the user's feedback refine uncertain section boundaries.

## Align the performance

Keep original file hashes and the exact recording excerpt. Let `m` be MIDI
seconds, `a(m)` the matched recording position, and `s` the recording excerpt's
start. A cue appears at preview time `v = a(m) - s`.

Use several clear, independently recognizable events to establish alignment.
Waveform transients/onset energy can corroborate score entrances; do not assume
every transient represents the selected instrument. Examine residuals early,
middle, and late. A constant offset is adequate only while it explains the data.
If timing drifts, use a monotone piecewise-linear map through verified anchors.
Inspect local alignment around major transitions instead of stretching the whole
sequence to one suspicious note. Without the recording, recording synchronization
remains unverified.

An anchor table records MIDI seconds, matched recording seconds, and evidence.
Do not reuse another song's offsets. Keep preview and recording clocks visible
in renders and feedback notes.
For multiple preview files, record each standalone clip's recording start and
offset within the full preview. Its player time starts at zero even when an
on-screen full-show clock does not; resolve feedback against the named clip.

For checked interpolation, `scripts/map_timing.py` accepts an alignment JSON:

```json
{"anchors": [{"midi_s": 30, "recording_s": 27.8}, {"midi_s": 60, "recording_s": 57.7}]}
```

```bash
python3 scripts/map_timing.py alignment.json --midi-seconds 45 60 --excerpt-start 30
```

It requires finite, strictly increasing times in both clocks and rejects queries
outside the supplied range. The `RecordingMap` class is also importable by project
scripts. Negative preview times are retained, allowing a note starting before
an excerpt to carry into it. Add supported anchors for later passages; annotate
estimated tail coverage as an estimate instead of treating it as measured.

A numerical best onset correlation is not always a useful anchor. Quiet fades,
repeated subdivisions, sustained chords, and sparse percussion can create
plausible peaks a subdivision away from the musical alignment. Compare neighboring
windows and clear ensemble entrances before accepting a new offset. If the quiet
tail is ambiguous, retain the last supported offset with stated uncertainty and
use the recording's measured decay to shape the ending. Do not force a late
realignment merely because a search returns a maximum.

## Direct attention across the scene

For a spread-out yard, the optional [large-yard motion profile](large-yard-motion.md)
adds rhythmic banks, literal whole-object sweeps and detailed-centerpiece roles.
Choose it when relevant to the viewing geometry and brief; it is not a reason to
slow an energetic passage or replace an accepted style automatically.

For each phrase choose who leads, who answers, what supports it, and what rests.
Vary relationships as the arrangement develops. A melody might start as a call
across the garden, become mirrored pairs, then join an ensemble accent. A piano
figure might drive small foreground props while tall forms hold a quieter shape.
Keep simultaneous ideas legible; a strong foreground and restrained bed often
read better than every prop making a different gesture.

Useful motif development:

- Call/response, outside-in gathering, reversal, paired answers, passing a spark.
- One prop becomes a pair, then the full scene as the arrangement grows.
- A repeated phrase keeps its identity while changing direction, coverage, or
  palette. Carry approved motifs when they still fit.
- A release can hold, decay, hand off, or leave darkness. Do not replace every
  sustained note with another attack or force quiet sections to stay busy.

Whole-tree silhouettes, local notes, wrapping stripes, and spatial waves serve
different ideas. Choose them for the scene and user preference. Avoid making
pitch-height bouncing the default interpretation of every melodic run.

## Make timing and contrast visible

Use actual onsets for articulated notes. Smooth interpolation between future
pitch samples moves before the upcoming note; use a held current value and an
after-onset attack unless anticipation is intentional. Quantize to the first
exported frame at or after the onset and report the resulting delay. Repeated
notes need separate entrances when that rhythm matters.

Bushes and dense props may need short, distinct pulses with a readable gap;
tall props may sustain a supporting form. Choose pulse lifetime relative to
inter-onset spacing, frame rate, viewing distance, density, and live brightness.
The successful ~0.11-second bush pulses in one garden are a worked example,
not a universal constant. Inspect the actual exported frames.

Palette decisions should distinguish sections without smearing their entrances.
Consider hue, luminance, coverage, and the surrounding bed together. Pale blue
to white can be subtle; red/green can be strong but is not required. A model's
glow is illustrative, not a calibrated prediction of outdoor visibility. Preserve
hardware brightness/current settings unless changing them is in scope.

At handoffs, check pickups, overlapping instruments, the final lead note and
its release. A palette can announce a real accent before coverage recedes;
that can be intentional. Explain the relationship instead of calling every
overlap an error. Reserve large global changes for supported musical moments.

## Revise from observations

Translate feedback into a specific hypothesis: bushes blend across attacks,
a tree moves toward the next pitch early, a final note loses its visual landing,
or a color turn precedes the brass. Compare the affected phrase and adjacent
boundaries. Preserve unrelated approved passages, then prove that the revision
changes the intended behavior. A draft's held final pose is not automatically a
section ending when more music is added.
