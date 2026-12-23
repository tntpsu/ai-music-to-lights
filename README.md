# Music to Lights: AI Light Show Choreography

Turn music and your lighting layout into a choreographed show.

**[Watch the demo and get started →](https://tntpsu.github.io/ai-music-to-lights/)**

Two agent skills for designing and reviewing a musical light show around the
actual scene: trees, bushes, stars, arches, and the spaces between them.

Give the agent a MIDI, the recording you will play, a map of the lights, and your
creative preferences. Work in short previews, then expand the ideas you like.
Musical phrases guide the colors, motion, and where the audience looks.

![An original demo with a spiral tree, a center tree and star, and a bush](examples/original-demo/preview.gif)

*Silent model preview of the included original 16-second example. Its geometry,
pixel counts, and music are synthetic. [Watch with music](https://tntpsu.github.io/ai-music-to-lights/#demo)
or [generate the example locally](docs/getting-started.md#try-the-offline-example).*

## What is included

- The [Codex skill](skills/midi-light-choreography/SKILL.md), with guidance for
  musical phrasing, recurring sections, palettes, and changing visual roles.
- An optional [large-yard motion profile](skills/midi-light-choreography/references/large-yard-motion.md)
  for rhythmic whole-prop groups, quicker object sweeps and playful centerpiece
  detail across a spread-out scene.
- A [review-and-repair skill](skills/light-show-review/SKILL.md) for timing,
  held-note handoffs, visual discontinuities, and scoped corrections.
- Helpers for MIDI analysis, scene validation, and explicit MIDI-to-recording
  timing anchors, plus a score-side scanner for notes crossing handoffs.
- An original offline example that generates MIDI, audio, a scene, a cue plan,
  RGB frames, and a model preview from those same frames.
- [A parts list with purchase sources](docs/parts.md), a [setup guide](docs/setup.md),
  and [lessons from the reference build](docs/reference-build.md).

The skills provide creative/review workflows and analysis tools. A coding agent or
sequencer still authors the choreography and connects it to a renderer/exporter.
This repository does not include a production player, an xLights/FPP exporter,
automatic wiring discovery, or a guaranteed chorus detector. It can guide those
integrations; the small example renderer demonstrates one possible approach.

## Start here

In Codex, paste this request:

```text
$skill-installer Install the midi-light-choreography skill from https://github.com/tntpsu/ai-music-to-lights/tree/main/skills/midi-light-choreography
Also install light-show-review from https://github.com/tntpsu/ai-music-to-lights/tree/main/skills/light-show-review
```

For a manual installation:

Clone the repository, or download its ZIP from GitHub:

```sh
git clone https://github.com/tntpsu/ai-music-to-lights.git
cd ai-music-to-lights
```

Python 3.11 or newer is recommended for the
helpers. To install both skills for your user account:

```sh
python3 scripts/install_skill.py
```

The installer copies the skills into `~/.agents/skills` and refuses to replace
existing installations. Already have the choreography skill? Add the new review
skill with `python3 scripts/install_skill.py --skill light-show-review`.
See [installation and example commands](docs/getting-started.md) for another
destination, dependencies, and troubleshooting. Each skill can be used on its own.

First obtain the exact recording as a usable audio file, then find and inspect a
MIDI arrangement. The [recording and MIDI guide](docs/getting-started.md#get-the-recording-then-find-a-midi)
explains buying/downloading the audio, searching for MIDI, and checking that they
match. You can ask the agent to help find both inputs.

Then ask Codex:

```text
Use $midi-light-choreography with my MIDI, recording, and scene map.
Start at 0:30 in the recording and design a 10-second model preview with music.
Theme: winter blue and gold, with red and green saved for a later big entrance.
Let the center tree lead sometimes and the other props answer it.
Keep the live show unchanged while we review the preview.
```

After reviewing it:

```text
I like this. Continue for the next 30 seconds. Preserve the approved frames and
audio, develop the musical ideas, and change palette at the next supported phrase
entrance. Show me the full preview and a separate clip of the new section.
```

Then run a focused second pass:

```text
Use $light-show-review to check the full preview for early transitions,
lost held notes, sudden resets, and timing drift. Repair confirmed defects in a
new preview, preserve intentional overlaps and approved choreography, and verify
that everything outside the repair intervals remains unchanged.
```

“Review” alone reports findings without editing the approved show. “Review and
repair” creates a corrected revision and checks it. See the
[review guide](docs/reviewing-shows.md) for evidence, examples, and limitations.

## How a show is developed

1. Map each light to both its physical position and controller address.
2. Align recognizable MIDI events to the specific recording. MIDI time,
   recording time, and preview time are separate clocks.
3. Identify phrases and repetitions, then plan foreground props, motifs,
   palettes, transitions, and releases.
4. Compile the choreography to light frames and render those frames in the model.
5. Review with the recording, preserve approved sections, and expand. Use the
   review skill after extensions and over the finished show to find discontinuities.
6. Export through an appropriate playback adapter when live deployment is requested.

Color preferences are part of the brief. Repeated sections can return to a
recognizable palette with variation. Instrumental music can use A/B/reprise labels
when verse/chorus labels are unsupported. A prop can carry the melody, become a
background texture, or answer another prop as the arrangement changes.

## Hardware and compatibility

The reference build uses a Raspberry Pi, Ethernet-connected QuinLED Dig-Quad
controllers running WLED, and 12V WS2811 pixels with xConnect cables. See
[the purchased parts](docs/parts.md) for vendors and verified details.

The Lowe's 9-foot RGB center tree is an **experimental conversion**. Its supplied
adapter is 5V; its pixel protocol, count, and wire order still need verification.
The synthetic center tree in this example is not its wiring map.

The skill can work with other scenes and renderers. The included validator covers
RGB pixels; other fixture types need an explicit adapter.

## Development and contributions

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python skills/midi-light-choreography/scripts/test_helpers.py
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python examples/original-demo/generate_demo.py
```

The example writes to `build/demo/` and never contacts hardware. It checks its
routing, reserved black addresses, frame lengths, and audio duration. See
[contributing](CONTRIBUTING.md) for useful improvements and validation expectations.
No extra AI skills are required to contribute. Git, Python, and Markdown cover
the core workflow; Codex's skill-creation guidance is optional for skill authors.

Code, documentation, and the original generated example are offered under the
[MIT license](LICENSE). Music, MIDI arrangements, product photos, and firmware
from third parties retain their own terms. Commercial song files and private
deployment settings are not distributed here.
