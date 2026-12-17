# Find notes crossing a handoff

`scripts/find_crossing_notes.py` finds score notes that start before a boundary
and end after it. It highlights a common section-filtering hazard. It does not
inspect light frames, decide which instrument should lead, infer musical
sections, apply repairs, or establish that a crossing note was lost.

Normalize a copy of project events to this small input, leaving the project's
native format intact. All times must already use **full-preview seconds**,
including the recording alignment and excerpt offset. MIDI key durations need
interpretation for audible sustain and pedal. Negative starts allow a note
already sounding at the beginning of the excerpt.

```json
{
  "clock": "preview",
  "fps": 25,
  "notes": [
    {"id": "lead-a", "start_s": 1.6, "end_s": 2.32}
  ],
  "boundaries": [
    {"label": "Piano takes foreground", "at_s": 2.0}
  ]
}
```

Note IDs must be unique strings. Notes and boundaries may be unordered; all
numbers must be finite, FPS positive, and note end at or after its start. A note
attacking or ending exactly on the boundary is not a carried note. Zero-length
events are accepted and cannot cross a boundary. This input has no hardware
addresses and imposes no scene schema.

From this skill's folder:

```sh
python3 scripts/find_crossing_notes.py assets/handoff-example.json
```

The JSON result lists crossing note IDs, their releases, time remaining at each
boundary, and first export frame at/after the boundary and release. Intervals
are half-open: a gesture ending at frame 58 covers frames through 57. It may
release at frame 58 (2.32 seconds at 25 fps), after all earlier samples of that
note remain represented. Quantization information is descriptive, not a
perceptual pass/fail threshold.

Inspect the actual compiled and encoded output at these candidates. Record an
intentional foreground handoff as such; an accompanying held note need not own
the same prop for its entire duration. The included example is original,
synthetic event data. It is not a wiring map or a commercial-song transcription.

The command requires only Python's standard library. It exits zero for a valid
scan whether candidates exist or not; malformed input exits nonzero. A nonempty
candidate list does not mean the show failed, and an empty list does not mean it
passed a complete review.
