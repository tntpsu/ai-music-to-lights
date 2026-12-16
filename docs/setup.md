# From a scene model to physical lights

You can design and preview with no hardware. A physical show adds a power plan,
verified pixel routing, a network transport, and synchronized audio playback.
This guide describes the reference architecture. The deployment adapter and
production player are project-specific and are not shipped in this repository.

```mermaid
flowchart LR
    M[MIDI] --> C[Aligned musical cue plan]
    A[Recording] --> C
    S[Scene map and creative brief] --> C
    C --> F[RGB timeline]
    F --> V[Model preview with music]
    F --> E[Export and playback adapter]
    A --> E
    E --> P[Raspberry Pi player]
    P --> N[Ethernet switch]
    N --> W1[WLED controller 1]
    N --> W2[WLED controller 2]
    W1 --> L1[Pixels]
    W2 --> L2[Pixels]
    P --> O[Audio interface]
    O --> R[Speakers or FM transmitter]
```

## 1. Establish the electrical system

Record the voltage and pixel type of every string, wire sizes, cable lengths,
fused outputs, and power injection. Match supply voltage to the pixels. A
controller's supported voltage range does not mean it converts every output to
the voltage a prop requires.

The reference pixels are **12V WS2811**. The experimental Lowe's tree's original
adapter is **5V**. Keep that distinction in the parts list and wiring plan.

Follow the [Dig-Quad manufacturer's guidance](https://quinled.info/quinled-dig-quad/)
for your board revision and the [WLED LED compatibility guide](https://kno.wled.ge/basics/compatible-led-strips/)
for supported types. Use a suitable enclosed assembly for mains-powered supplies;
the LRS-350-12 purchase link is not an outdoor enclosure or an AC wiring guide.
Size wires, fuses, and power injection for the actual load. Software brightness
and current settings do not replace electrical protection.

## 2. Confirm each output and pixel map

On a new installation, identify one output at a time at low brightness: color
order, first and last pixel, direction, and physical count. Record gaps and link
pixels as well as visible props. The scene's controller indices are zero-based
and local to that controller. Output numbers and model-wide offsets are separate.

For a spiral, note which end starts, winding direction, and approximate height.
For a matrix/tree, record strand order, row direction, and any serpentine return.
Mark estimated geometry explicitly. Validate the scene with `validate_scene.py`.

Keep network addresses and device credentials in local configuration. A public
scene can use controller IDs such as `c1` and `c2`; it does not need a home network map.

## 3. Configure and test transport

The reference player sends DDP over Ethernet to WLED. WLED documents DDP on UDP
port 4048. DDP packet addressing is local to the receiving controller; the sender
must slice a combined timeline into the correct controller buffers. WLED does
not use the optional DDP timecodes for synchronization, so the player must pace
the frames. See [WLED's DDP documentation](https://kno.wled.ge/interfaces/ddp/).

Keep controller identities, color order, output counts, reserved black addresses,
master brightness, and current limits explicit in the adapter. Do not infer these
settings from a pretty model. A new player should first be tested with a small,
bounded identification pattern, then the intended show.

Long pixel cables can require different signal conditioning or a suitable
buffer/differential link. Use [QuinLED's data signal guidance](https://quinled.info/data-signal-cable-conditioning/)
and test the installed cable; there is no single guaranteed xConnect run length.

## 4. Align audio and sequence playback

The MIDI describes a score; the recording can differ in tempo, pickups, and
releases. Measure multiple recognizable events and use explicit timing anchors
before rendering. Preview time begins at the selected recording excerpt, not at
MIDI zero. Keep the recording's ending decay when producing a complete show.

For a custom Pi player, advance the light timeline from audio actually consumed
by the playback device. Bytes written into an audio buffer can be ahead of what
is audible. A free-running wall timer can also drift through a long loop. The
reference custom player uses an ALSA playback-position clock and shared integer
sample/frame counts; see [ALSA PCM documentation](https://www.alsa-project.org/alsa-doc/alsa-lib/group___p_c_m.html).
This repository provides the timing workflow, not that production service.

Select an audio device supported by the Pi you own. The reference unit's analog
headphone output feeds a separate FM transmitter; other Pi models may need USB
or HDMI audio. See [Raspberry Pi setup documentation](https://www.raspberrypi.com/documentation/computers/getting-started.html).
Set a useful output level without clipping, and check at the receiver as well as
at the Pi.

## 5. Preview, deploy, and verify

Use the compiled light frames in both preview and export. Review them with the
recording at phrase entrances, attacks, releases, big color changes, the join
between revisions, and the repeat. Preserve approved frame/audio prefixes when
extending a show.

When deployment is requested, back up the installed assets, install the intended
version, and check the controller routing and audio through a repeat. Keep unrelated
networking, brightness, volume, and schedules unchanged. If installation fails,
stop or restore the known working version before further changes.

## Common faults

| Symptom | First things to distinguish |
| --- | --- |
| Colors are swapped | RGB byte order versus the artistic palette. |
| Wrong prop responds | Controller-local routing, output start/count, and reserved gaps. |
| Lights lead or lag throughout | Recording alignment, output latency, and which clock the player follows. |
| Timing drifts later in the song | Performance tempo differences versus playback-clock drift. |
| Flicker after a long cable | Data integrity, reference ground, voltage drop, and power delivery. |
| Pi disappears while controller Ethernet still works | Pi uplink/connectivity versus the local show network; inspect evidence before changing multiple settings. |

A Wi-Fi channel lock alone does not establish signal strength or explain a
disconnect. Record link quality, association events, reachability, and power state
around the failure; avoid calling an unverified theory the cause.
