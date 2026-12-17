# Working in this repository

This is a public package of choreography/review skills, small Python helpers,
an original offline demo, and documentation. It is not a production light player.
Read `CONTRIBUTING.md` for setup, repository layout, and validation commands.

- Keep `midi-light-choreography` focused on authoring and `light-show-review`
  focused on inspecting completed output and scoped repairs. Both must remain
  usable independently. Shared project formats should be reused through explicit
  adapters, not forced onto every existing show.
- Review-only requests do not mutate approved shows. Repair requests produce a
  separate revision, verify the changed interval, and compare preserved frames
  and audio. Preserve intentional overlaps and creative preferences.
- MIDI, recording, full-preview, and review-clip clocks must be named. Treat
  crossing-note scans as candidates, not proof of a rendering defect or repair.
- Avoid machine-specific paths, network settings, credentials, receipts,
  commercial recordings/MIDI, and private house layouts in public fixtures.
  Use original synthetic examples and inspect generated JSON for private paths.
- Keep Python helpers compatible with 3.11+. Prefer the standard library; add
  dependencies only for a demonstrated need. Keep installation non-destructive.
- Run the checks relevant to changes. For helper/installer changes, run both
  `python skills/midi-light-choreography/scripts/test_helpers.py` and
  `python -m unittest discover -s tests -v`. For renderer/scene changes, regenerate
  the original demo and validate its scene as described in `CONTRIBUTING.md`.
- Describe offline tests separately from listening, physical hardware tests,
  and live deployment. Publishing a package is not authorization to contact or
  reconfigure a contributor's lights.
