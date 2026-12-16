# Contributing

Useful contributions include scene adapters, rendering/export integrations,
musical-direction improvements, and small original examples that others can run
without hardware. Keep vendor links and component status accurate. Distinguish
measured hardware from estimates and experiments.

For helper changes, run:

```sh
python3 -m pip install -r requirements.txt
python3 skills/midi-light-choreography/scripts/test_helpers.py
python3 examples/original-demo/generate_demo.py
```

Add focused checks for new behavior or a reproduced defect. Preserve controller
address ownership, unused black addresses, full tempo maps, explicit timing
anchors, and unchanged approved frames/audio when revising a show.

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
