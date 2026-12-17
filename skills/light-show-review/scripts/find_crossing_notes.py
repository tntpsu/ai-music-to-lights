#!/usr/bin/env python3
"""List held-note handoff candidates in already aligned preview-time events."""
import argparse
import json
import math
from pathlib import Path


def finite(value, label):
    if type(value) not in (int, float) or not math.isfinite(value):
        raise ValueError(f'{label} must be a finite number')
    return float(value)


def first_frame(seconds, fps):
    # One representable step handles multiplication round-off at exact frames.
    position = seconds * fps
    if not math.isfinite(position):
        raise ValueError('Time multiplied by FPS must be finite')
    return math.ceil(math.nextafter(position, -math.inf))


def find_crossing_notes(data):
    if not isinstance(data, dict) or data.get('clock') != 'preview':
        raise ValueError('Input clock must explicitly be preview')
    fps = finite(data.get('fps'), 'fps')
    if fps <= 0:
        raise ValueError('fps must be positive')
    if not isinstance(data.get('notes'), list) or not isinstance(data.get('boundaries'), list):
        raise ValueError('notes and boundaries must be arrays')
    notes, ids = [], set()
    for row in data['notes']:
        if not isinstance(row, dict):
            raise ValueError('Each note must be an object')
        note_id = row.get('id')
        if not isinstance(note_id, str) or not note_id.strip() or note_id in ids:
            raise ValueError('Each note needs a unique nonempty string id')
        start = finite(row.get('start_s'), 'start_s')
        end = finite(row.get('end_s'), 'end_s')
        if end < start:
            raise ValueError('Note end_s must be at or after start_s')
        if not math.isfinite(end - start):
            raise ValueError('Note duration must be finite')
        first_frame(start, fps)
        first_frame(end, fps)
        notes.append((start, end, note_id))
        ids.add(note_id)
    boundaries = []
    for row in data['boundaries']:
        if not isinstance(row, dict):
            raise ValueError('Each boundary must be an object')
        label = row.get('label')
        if not isinstance(label, str) or not label.strip():
            raise ValueError('Each boundary needs a nonempty label')
        at = finite(row.get('at_s'), 'at_s')
        first_frame(at, fps)
        boundaries.append((at, label))
    results = []
    for at, label in sorted(boundaries):
        crossing = [dict(note_id=note_id, start_s=start, end_s=end,
                         remaining_s=end-at,
                         release_frame=first_frame(end, fps),
                         first_frame_at_or_after_release_s=first_frame(end, fps)/fps)
                    for start, end, note_id in sorted(notes) if start < at < end]
        results.append(dict(label=label, at_s=at,
                            first_frame=first_frame(at, fps),
                            crossing_notes=crossing))
    return dict(clock='preview', fps=fps, boundaries=results,
                crossing_note_boundary_pairs=sum(len(r['crossing_notes']) for r in results),
                scope='Score-side candidates only; inspect compiled and encoded frames before classifying or repairing.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('events', type=Path, help='JSON in aligned full-preview seconds')
    args = parser.parse_args()
    try:
        result = find_crossing_notes(json.loads(args.events.read_text()))
        print(json.dumps(result, indent=2))
    except (OSError, ValueError, OverflowError) as error:
        parser.exit(1, f'{error}\n')


if __name__ == '__main__':
    main()
