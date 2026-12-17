# Contributing

Useful contributions include scene adapters, rendering/export integrations,
musical-direction and review improvements, and small original examples that
others can run without hardware. Keep vendor links and component status accurate. Distinguish
measured hardware from estimates and experiments.

## Tools and optional skills

No additional AI skills, paid service, or lighting hardware is required to
contribute. Git and Python 3.11+ cover the code workflow. Skill instructions and
guides are Markdown; the landing page is plain HTML/CSS/JavaScript with no build
system. Install the Python dependencies below for the MIDI helpers and demo.
The handoff scanner and repository tests use only the standard library.

Codex is optional. If using it, the included `AGENTS.md` describes repository
boundaries. Codex's built-in `$skill-creator` can help edit skill instructions,
and `$skill-installer` can install them for personal use; neither is a dependency
of the contributed package. Video/audio inspection tools are useful for a real
show review when available. FFmpeg is optional for the original demo's MP4;
there is no requirement to buy hardware or install a player for a documentation fix.

## Find the right place

| Change | Location |
| --- | --- |
| Musical planning, scene direction, recording alignment | `skills/midi-light-choreography/` |
| Completed-show review, discontinuities, scoped repair | `skills/light-show-review/` |
| User installation | `scripts/install_skill.py` |
| Original, redistributable examples | `examples/` and skill `assets/` |
| Usage, setup, parts, review guide | `docs/` and `README.md` |
| Website | `docs/index.html`, `docs/assets/site.css`, `docs/assets/site.js` |
| Repository and review-helper regression tests | `tests/` |

Keep the two skills independently usable. Link shared project concepts rather
than copying substantial instructions into multiple files. A review helper that
finds candidates must not be advertised as a full automatic reviewer or fixer.

## Develop and validate

Fork the repository, clone your fork, and create a topic branch. From its root:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python skills/midi-light-choreography/scripts/test_helpers.py
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python examples/original-demo/generate_demo.py --no-video
.venv/bin/python skills/midi-light-choreography/scripts/validate_scene.py build/demo/scene.json
```

Add focused checks for new behavior or a reproduced defect. Preserve controller
address ownership, unused black addresses, full tempo maps, explicit timing
anchors, and unchanged approved frames/audio when revising a show.

For instructions-only changes, review skill names/descriptions, relative links,
and example commands. For helper or installer changes, run the relevant tests
above; CI runs the regression suite on Python 3.11 and 3.13. For renderer/scene
changes, regenerate and inspect the demo; omit `--no-video` to include an MP4
when FFmpeg is available. A skill-format validator supplied by your agent client
is useful when available, but it is not required and does not prove musical quality.

Test installation without altering your own skills:

```sh
python3 scripts/install_skill.py --directory build/test-skills
```

The installer refuses existing destinations. Use a fresh temporary directory for
another test, or `--skill light-show-review` to add just that skill to a different
test root.

## Propose the change

Open a pull request explaining the concrete problem, resulting behavior, and
checks performed. For timing/review changes, include an original synthetic case
or licensed fixture that reproduces the problem, plus evidence that an intentional
overlap is preserved. Keep an uncertain musical judgment separate from a measured
rendering defect. Report testing you could not perform; do not imply a listening
pass or hardware validation from an offline test.

For an exporter or player, document the frame format, routing, playback clock,
brightness handling, and what was actually tested. Describe offline validation
separately from physical hardware validation.

The initial package was checked on December 16, 2026 with Python 3.14,
Mido 1.3.3, and Pillow 12.3.0. The helper regression checks and generated demo
passed locally. The optional encoded demo had 400 video frames over 16 seconds,
zero measured decoded-audio offset, and no decoding errors. The GitHub workflow
defines additional Python versions; those hosted jobs run after publication.

Use original or appropriately licensed fixtures. Keep recordings, MIDI
arrangements, photos, credentials, receipts, and deployment details that you
cannot redistribute out of commits and issue attachments. Review generated
analysis files too: they can contain absolute source paths.
