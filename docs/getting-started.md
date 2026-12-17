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

Keep personal inputs in an ignored `local/` directory. Supply a recording you can
use, a MIDI, a drawing or measured scene map, known wiring, and any approved
previous version. Start with a short passage.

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
