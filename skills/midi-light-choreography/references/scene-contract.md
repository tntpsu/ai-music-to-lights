# Portable scene contract

Use this only when a project lacks a suitable scene model. A controller ID and
local pixel index express routing; geometry expresses where the audience sees
the pixel. Model ordering must not be mistaken for controller wiring order.

`assets/example-scene.json` is a hypothetical scene with two trees and a bush,
two controllers, and four intentionally unused addresses. From the skill folder:

```bash
python3 scripts/validate_scene.py assets/example-scene.json --out validation.json
```

This validates a declared mapping; it cannot discover physical wiring or prove
a power supply is adequate.

| Field | Meaning |
| --- | --- |
| `schema_version` | Integer `1`. |
| `name` | Human-readable scene name. |
| `fps` | Positive integer frame rate selected for the export/backend. |
| `geometry` | `units`, `view` (`front`, `top`, or `3d`), and boolean `estimated`. |
| `controllers[]` | Unique `id`, positive `configured_pixels`, optional `outputs`. |
| `outputs[]` | Unique `id` within its controller, zero-based local `start`, positive `count`. Ranges cannot overlap. |
| `props[]` | Unique `id`, `kind`, optional semantic `groups`, and nonempty `pixels`. |
| `pixels[]` | `controller`, zero-based local `index`, absolute scene `position: [x,y,z]`; optional normalized `path_u` and `height_u`. |
| `reserved_pixels[]` | Controller ID, zero-based `start`, positive `count`; intentionally unpopulated addresses that must export black. |

Every configured address must belong to exactly one physical pixel or one
reserved range. A physical pixel belongs to one prop. Use group tags to include
a prop in multiple artistic selections. When outputs are supplied, every active
pixel must fall within an output range. Reserved ranges may occupy unassigned
gaps. Do not invent an output map from a top-down drawing.
Include active connector/link pixels even if the source's visible-prop list
omits them; grouping only that list can silently lose part of a string.

Coordinates: x runs audience-left to right, y runs away from the audience, z is
height. A top view plots x/y; a front view plots x/z. Renderers can choose another
camera explicitly. `path_u` is progress along the installed light path, including
its direction. `height_u` is normalized height on its prop. Neither is inferred
from pixel array order. For spirals, record measured or estimated winding
direction, string start/end, and pitch when generating coordinates. A sketch
does not establish exact height, depth, spacing, or electrical boundaries.

## Adapter boundaries

- Preserve the original scene and record any schema transformation. Compare
  counts and routing, including gaps. Semantic groups describe visual roles;
  they do not bind an instrument to a prop.
- Keep a stable address mapping between geometry, preview frames, and export.
  Write down each controller's buffer span in a concatenated model.
- Network packet offsets refer to that controller's buffer, not the model's
  global index. Verify the selected protocol/firmware.
- Fixtures with dimmer, RGBW, pan/tilt, or other channels need an explicit
  channel model/adapter; this RGB helper is not a universal DMX fixture patch.
- Live identities, pixel counts, color order, voltage, and current limits need
  deployment-specific evidence. This helper is read-only and offline.
