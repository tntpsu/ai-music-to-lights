# Getting started

## Install the skills

Use a local checkout of this repository and run:

```sh
python3 scripts/install_skill.py
```

This copies both `skills/midi-light-choreography/` and `skills/light-show-review/`
to folders with the same names under `~/.agents/skills/`. That is the user-level
location in the
[Codex skills documentation](https://learn.chatgpt.com/docs/build-skills), checked
December 16, 2026. Restart Codex if the skill does not appear.

You can also copy either skill folder yourself. For a different installation root:

```sh
python3 scripts/install_skill.py --directory /path/to/your/skills
```

Some older environments use `~/.codex/skills`. Select that location only if your
client uses it. The installer refuses an existing destination, so review and
back up your installed version before replacing it manually.

To add only the review skill to an existing choreography installation:

```sh
python3 scripts/install_skill.py --skill light-show-review
```

Use `--skill midi-light-choreography` for the authoring skill alone. The installer
checks all selected destinations before copying. Installing one skill does not
require the other; the review skill can inspect a show from an existing renderer.

Installing the skills does not install Python packages, firmware, or a player.
Their guidance can be used without running the helpers.

## Try the offline example

From the repository root:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python examples/original-demo/generate_demo.py
```

Open `build/demo/preview.gif` and listen to `build/demo/original.wav`. The GIF is
silent. The generated MIDI and WAV share a clock, so their alignment anchors are
identity anchors. A real MIDI and commercial recording normally require measured
alignment.

If FFmpeg is installed, the same command also creates `build/demo/preview.mp4`
with the original audio. Use that file to review the timing together. GIF and
video images are sampled from the exported RGB frames; the video is 25 fps and
the smaller GIF is 12.5 fps.

The example produces:

| File | Purpose |
| --- | --- |
| `original.mid`, `original.wav` | A newly generated 16-second musical exercise. |
| `scene.json` | Estimated geometry and explicit local controller addresses. |
| `alignment.json` | MIDI/recording anchors and their evidence. |
| `midi-analysis.json` | Notes, tempo, meter, and markers extracted by the skill helper. |
| `cues.json` | Two authored phrases with foreground, motif, and palette decisions. |
| `frames.rgb` | 400 RGB frames at 25 fps, including reserved black addresses. |
| `preview.gif`, optional `preview.mp4` | Model views from those frames. |
| `manifest.json` | Controller buffer spans, file hashes, and validation results. |

The scene has 204 visible pixels and four reserved addresses across two fictional
controllers. The center body has eight strings of twelve pixels, plus a separate
twelve-pixel star. Those numbers describe only this teaching example.

## Bring your own scene and music

### Get the recording, then find a MIDI

The recording is what the audience hears. The MIDI describes notes and parts
that help us design the lights; buying the recording does not normally include
a MIDI.

1. **Choose the exact recording.** Note the artist, album, and version. Studio,
   live, cover, edited, and remastered versions can have different entrances,
   arrangements, and durations.
2. **Get a local audio file.** Use a recording you already have permission to use,
   or buy a downloadable copy from a music store. For example, Apple's
   [iTunes Store on Mac](https://support.apple.com/guide/music/mus14076f9d/mac)
   supports buying and downloading music. Supply a normal audio file the
   renderer can decode, such as MP3, M4A, WAV, or FLAC. A streaming link or an
   offline subscription download inside an app is not necessarily an accessible
   audio file. Confirm the file actually opens in your workflow.
3. **Search for a MIDI arrangement of that song.** Ask the agent to help search,
   or look on sources such as [Songparts](https://songparts.com/),
   [MuseScore](https://musescore.com/), and
   [Online Sequencer](https://onlinesequencer.net/). Check the actual download
   options and terms; access can vary by arrangement and may require an account
   or payment. A sheet-music PDF, an audio preview, or a ready-made lighting
   sequence is not a MIDI. Download a `.mid` or `.midi` file.
4. **Inspect the candidate before designing the show.** Parse it, check for
   warnings, and inspect its duration, tempo map, tracks, melody, and major
   entrances. Separate piano, guitar, bass, strings, and percussion parts can
   supply more musical detail than a reduced piano arrangement. A reduced
   arrangement can still help, but its missing voices must not be presented as
   known events from the recording.
5. **Match the MIDI to the recording.** Compare recognizable notes and phrase
   entrances near the beginning, middle, and end. Similar titles and durations
   are only a first check; the MIDI may use a different arrangement or tempo.
   Establish the recording alignment before rendering a short model preview.

For example, a [Wizards in Winter arrangement on Songparts](https://songparts.com/songs/trans-siberian-orchestra/wizards-in-winter/by4UKuHBlQcGJFez/play)
offered **Download → MIDI** when checked on December 17, 2026. The downloaded
file parsed as 15 musical tracks plus a conductor track, 7,893 notes, and about
3:03, without parser warnings. This is a third-party arrangement, not a verified
transcription of every recorded part; its match to your chosen audio still needs
checking. The recording is a separate input.

You can ask:

```text
I want to use [song] by [artist], the [album/version] recording.
Help me find a downloadable recording and a suitable MIDI arrangement.
Check the actual MIDI file and compare it with my audio before creating the
preview. Tell me if an input needs a purchase or sign-in; do not substitute a
different performance without explaining the effect on the show.
```

If a suitable MIDI cannot be found, the next options are another arrangement,
a score you can export to MIDI, or transcription from audio. These require
inspection and may lose musical detail; this repository does not include a
guaranteed audio-to-MIDI converter. Report that limitation before treating
estimated notes as verified.

### Organize the inputs

Keep personal inputs in an ignored `local/` directory. Supply a recording you can
use, a MIDI, a drawing or measured scene map, known wiring, and any approved
previous version. Start with a short passage.

Record the audio version, MIDI source page/arranger, and file hashes with the
private project. Keep downloaded commercial recordings and third-party MIDI out
of public commits unless you have redistribution rights. The repository's MIT
license covers its original package, not downloaded songs or arrangements.

The [portable scene contract](../skills/midi-light-choreography/references/scene-contract.md)
describes the JSON format. Its small [starter scene](../skills/midi-light-choreography/assets/example-scene.json)
can be copied and adapted. An existing project format is also fine if the adapter
preserves routing, counts, and geometry.

```sh
.venv/bin/python skills/midi-light-choreography/scripts/validate_scene.py local/scene.json
.venv/bin/python skills/midi-light-choreography/scripts/analyze_midi.py local/song.mid --out local/midi-analysis.json
.venv/bin/python skills/midi-light-choreography/scripts/map_timing.py local/alignment.json --midi-seconds 45 60 --excerpt-start 30
```

Copy the [creative brief](../examples/templates/creative-brief.json) and
[alignment example](../examples/templates/alignment.json) if useful. The anchor
numbers in that template are invented; replace them with times you verified in
your own recording. The mapper rejects queries outside the measured range.

Ask the agent to use `$midi-light-choreography`, name your files, and describe
what you want the audience to feel. Useful preferences include colors to favor
or exclude, how prominent the center prop should be, motion you dislike, and
whether transitions should be sharp or gentle.

### Choose motion for a spread-out yard

The optional [large-yard profile](../skills/midi-light-choreography/references/large-yard-motion.md)
uses coordinated whole-object groups and sweeps while a centerpiece can keep
faster musical detail. It aims for clarity across distant props while preserving
the song's energy. It is a creative option; it does not change colors, install a
player or activate hardware. Copy the [planning brief](../skills/midi-light-choreography/assets/large-yard-brief.json)
or ask:

```text
Use the large-yard motion profile for my mapped scene. Start with 30 seconds.
Let broad groups answer the main rhythm and keep playful detail on the center
tree. Add occasional one-object-at-a-time on/off sweeps in audience left/right
order. Make them brisk enough for the music; use musical subdivisions if needed.
Try the switched decorations as steady scenery. Keep my palette, hardware
limits and live show unchanged while we review the model.
```

The brief's fields guide the agent; they are not new command-line options for
the bundled helpers. Review the short preview before extending. A calmer spatial
arrangement can still have quick, musical movement.

## Review and expand

Review with the recording. Give timestamps in a named clock: for example,
“at 0:34 in this preview, the bushes answer too slowly.” Check attacks, releases,
major palette changes, and the handoff between sections.

When extending a version you like, ask for exact comparison of preserved frames
and audio samples. Then inspect the join and the new section. A valid MIDI map
alone does not prove the sequence follows the audible performance.

For a dedicated second pass, use `$light-show-review` after an extension or over
the completed show. Ask for a review to get findings, or explicitly request
repairs to create a corrected version and recheck the changed output:

```text
Use $light-show-review on the full preview, MIDI, recording, and compiled frames.
Check major transitions and held-note releases, including the joins between
extensions. Repair confirmed discontinuities in a new preview. Preserve the
accepted colors, intentional overlaps, scene, and soundtrack. Show the findings
and before/after evidence; keep live playback unchanged.
```

The [review guide](reviewing-shows.md) explains the workflow and its small
crossing-note helper. The helper uses only Python's standard library and supplies
candidates to inspect; it does not automatically judge or rewrite choreography.

For live playback, continue with [setup](setup.md). The generated `frames.rgb`
is a documented example buffer, not a file you can directly upload to WLED or FPP.
