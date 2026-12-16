# What the reference build taught us

The workflow grew from a garden display with two WLED controllers, trees, and
bushes. We developed an instrumental show in small previews, revised the music
timing and motion, and played the accepted sequence with audio from a Raspberry
Pi. A new cone-shaped RGB center tree is now being explored in a separate model.

## Start with musical gestures

Our early instrument-to-strand mapping was easy to explain but felt repetitive.
The useful change was to direct attention across the whole scene: foreground
entrances, answering props, shared chord gestures, and a quieter background.
A prop's role can change across a phrase.

MIDI notes give precise score events, but a gesture may cover a chord, a run,
or a sustained phrase. The recording decides which events the audience actually
hears. The skill keeps that distinction explicit.

## Use color as musical structure

Large palette changes work best when supported by an audible entrance or change
of texture. Repeated sections can regain their earlier palette and motif while
changing direction, coverage, or intensity. Red/green can be one chapter among
several; the user's preferences guide that choice.

Instrumental arrangements do not always have a useful “chorus.” A/B/reprise labels
with evidence and confidence are more useful than invented certainty.

## Treat preview feedback as timing evidence

A comment about 0:34 in a one-minute preview refers to that clip's clock. It is
not automatically 0:34 in the full recording. The skill records MIDI, recording,
and preview time separately.

One revision replaced bushes taking slow turns glowing with faster responses to
the audible notes. Another replaced repetitive tree motion with a more developed
scene. These became general instructions to inspect actual attacks and releases,
and to let motion develop with the music.

## Preserve accepted work while extending

We built in short passages, then expanded in 30-second sections. A copied demo
ending can become an early fade in the middle of a longer phrase. Changes to
shared helpers can also alter older frames even when their source text is intact.
Compare preserved frames and audio samples, then inspect the handoff separately.

## Model new hardware before claiming it works

The center tree provides a surface for fans, shutters, ribbons, and a separate
star accent. Its audience position matters to the choreography. A model can
explore those ideas before the electrical conversion is complete.

The Lowe's tree remains a prototype. Its adapter label establishes 5V, but the
pixel protocol, count, wire order, and replacement-controller compatibility are
still unverified. Concept sampling counts must not become hardware facts.
The public example uses an entirely fictional scene rather than the home's layout.

## Keep the music and lights on one playback clock

The custom Pi playback work exposed the difference between queued audio and audio
actually consumed. Following playback position and using shared sample/frame
counts made a repeatable synchronized loop possible. That is a design lesson for
an adapter, not a claim that this skill repository includes a complete player.

The commercial recording and third-party MIDI arrangement used during development
are not included. The public example generates its own musical exercise.
