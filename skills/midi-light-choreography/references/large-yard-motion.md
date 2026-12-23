# Optional motion for a large or spread-out scene

Use this profile when requested, or offer it when widely separated props are
hard to follow from the audience's usual view. There is no fixed yard-size
threshold. A compact scene may benefit too; a wide scene may intentionally use
another style. Retain explicit user preferences and the accepted preview.

## Separate spatial clarity from musical speed

Reducing chaotic activity does not mean making an energetic song slow. Reduce
the number of unrelated gestures competing for attention. Let broad groups
follow the main pulse or melody while a dense centerpiece carries faster
ribbons, fans, facets or other note detail. A supporting bed keeps the scene
legible between accents. Quiet passages can still have held pictures.

Start with a representative 20–30-second passage when the user has not set a
duration. Once its movement is accepted, preserve its frames/audio and extend
that visual vocabulary with phrase-aware variations. Avoid redesigning the
entire song after each local pacing correction.

## Build groups from the audience's view

Order objects by their apparent position from the intended viewing location,
using scene geometry or an explicit user order. Controller number and serial
pixel order do not establish audience left and right. Resolve overlapping
positions with an explicit order or a named group; mark estimated geometry.

Give each phrase a clear foreground. Useful options include:

| Pattern | Intended behavior |
| --- | --- |
| Rhythmic banks | Whole props in a few broad groups answer on the main beat, every two beats, or the relevant melody. |
| Cumulative on sweep | One object turns on at each step; completed objects stay on. |
| Cumulative off sweep | One object turns off at each step; completed objects stay off. |
| Moving chase | A lit window travels through objects; distinguish this from a cumulative sweep. |
| Outside-in gather | The edges answer before the middle, then hold a musical landing. |
| Wide color wash | A broad color boundary travels through whole objects. |
| Shared rise or swell | Several objects move together through one height or intensity arc. |

Keep the vocabulary recognizable on a reprise: reverse direction, exchange
foreground groups, grow coverage or restore the section's palette. Avoid
repeating a sweep every bar merely because it is available.

## Give sweeps a musical pace

Choose the sweep's start and landing from the phrase, then set its travel in
beats. For a fast passage, a whole-yard pass around two seconds may read better
than a lingering multi-bar wash; this is a starting example, not a universal
duration. Object count, spacing, viewing distance, tempo and export frame rate
all affect readability. Inspect the actual model before expanding.

Use played attacks where they fit. A musical subdivision may intentionally
carry intermediate spatial steps between played notes. Label those as spatial
echoes or subdivisions; do not claim the recording contains extra note attacks.
Map beat positions through the measured MIDI-to-recording alignment, including
tempo changes. Never speed up the audio or retime unrelated choreography just
to accelerate a sweep.

For a literal one-object-at-a-time sweep, give each transition a distinct output
frame. If the available frames or musical events cannot accommodate all objects,
adjust the passage, object selection or duration, or explicitly choose grouped
steps. Do not silently turn a requested individual sweep into simultaneous pairs.
Plan the handoff so a faster off sweep does not accidentally create a longer
black hold before the return.

Decide how a detailed centerpiece participates. It can join as one gated object,
with its internal animation continuing whenever on, or remain the foreground
while surrounding objects sweep. State the choice in the cue plan. A whole-prop
gate should include its star or other attached parts when that is the requested
object boundary.

## Handle simple fixtures deliberately

Fixed-color or switched decorations often work as steady scenery, long phrase
holds or a few major arrivals. Do not assign every percussion subdivision to
them simply because an outlet is available. Choose their role from the actual
fixture and user feedback; steady scenery is an option, not a rule for all AC
controllers. A drawing's color swatch does not recolor fixed-color bulbs.

Keep unassigned fixtures pending. Do not invent controller channels to make the
model look complete. Preserve hardware brightness/current limits separately
from artistic intensity, and check supporting props for unintended darkness.

## Record the option and check the result

The example [large-yard brief](../assets/large-yard-brief.json)
is a planning document for the agent, not a command-line flag or a renderer
configuration API. Record the profile, audience order, foreground roles,
patterns, sweep duration in beats, literal on/off semantics and fixture roles.
Keep palette preferences separate from movement preferences.

In the actual exported frames, verify:

- A literal cumulative sweep changes one whole object's on/off state per step
  in the specified spatial order, with no unintended extra edges between steps.
- A requested off state is actually off; a dim background is not an exact zero.
- Internal centerpiece detail survives where intended, and handoffs preserve
  supported held notes rather than clearing them accidentally.
- Repeated accents stay musical, supporting props remain visible when intended,
  and no old demo ending or unintended coverage reset interrupts the song.
- Accepted frame/audio intervals, routing, hidden/reserved masks and hardware
  limits remain preserved outside the declared revision scope.

Review the encoded preview and its soundtrack correspondence as well as the
source frames. Distinguish this from listening, outdoor viewing and measured
physical latency. Continue to use the existing deployment authorization boundary.
