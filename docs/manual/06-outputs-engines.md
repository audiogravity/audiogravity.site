# 6. Outputs & engines

Audiogravi<sup>ty</sup> can send the same music to very different destinations — a locally
attached DAC, a network speaker in another room — a UPnP renderer or, from version 1.1.0, a
Google Cast or AirPlay speaker —, or HQPlayer's DSP engine. The **output selector** switches
between them in one tap.

## The output selector

The outputs have a tab of their own in the Library: **Outputs**, next to **Sources** —
**Switch**, on the output line of the fullscreen player, opens it too. It lists:

- **This box** — the box's physical outputs (USB, optical, HDMI…), each named after the
  device it feeds, as your [audio topology](07-administration.md#audio-topology-signal-chain-map)
  names it, with the connector underneath. The one in use is framed, even while nothing
  plays — none while a network speaker plays instead —, and says **PLAYING** or **PAUSED**
  while the music goes through it. Pick one to make it the active output: while a network
  speaker plays, the music comes back to the box, at its place. They are the outputs of the
  player you hear: the box's own, or HQPlayer while it is the output. An HQPlayer on your
  network chooses its output itself: the one it plays on is framed while it plays, and a tap
  on another tells you to choose it there.
- **HQPlayer** — its card, with **Use as output** (see [HQPlayer](#hqplayer)).
- **Network speakers** — the UPnP renderers, Google Cast and AirPlay speakers the box
  knows, each named with what it is — **UPnP**, **Google Cast**, **AirPlay 2** or
  **AirPlay** — and its address on your network underneath: tap one to make it the output
  (see below). New ones are found in **Manage**, which the line under them opens.

With **Roon** as the source, the tab lists Roon's zones instead: tap the one to play in. The
player goes to it at once, and your next album plays there. A check mark shows the one chosen —
the same on all your screens —, and a zone says **PLAYING**, **PAUSED** or **LOADING…** while
Roon plays there.

Tapping a zone leaves the music where it plays. To take it along, press **Move here** beside the
zone: the music goes on there, with its queue, and the player follows. It is the music of the
zone chosen that moves, or else of the only one playing. When the zone it goes to is playing too,
you are asked first: the music that arrives replaces its own.

With music the box receives as the source — from an iPhone over AirPlay, say — it lists
the box's outputs only, for that receiver. Streaming services and media servers are
connected in **Manage**, at the top right of this tab and of **Sources** (see
[5. Library & streaming](05-library-streaming.md#manage)).

<img src="images/ios-outputs.webp" alt="The Outputs tab: the line Qobuz to Heed Abacus, playing, in FLAC 24-bit / 96 kHz; then, under This box, the analog output, the Heed Abacus on the optical output framed and marked PLAYING, and the three HDMI outputs" width="360" height="504">

The line at the top of the tab says what you are listening to and where it goes, as on
**Sources** (see [5. Library & streaming](05-library-streaming.md#what-plays-and-where)).

**The music follows the output you choose.** Choose another output while music plays —
a network speaker, or one of the box's outputs while a speaker plays — and it moves
there: from the track playing, at its place to the second, paused if it was paused, a
radio station live. The output you leave stops. Coming back to the box, a track already
in the box's queue is taken up there, and only what the queue lacks is added after it.
The track playing goes with the ones after it, up to 100 in all. When there are more, a
message says how many moved, and how many did not: the box keeps its own in its queue, and
those of a speaker you leave go with its list.
If the new output cannot play that music — a DSD track to a Google Cast or AirPlay
speaker —, it is not selected: the reason is shown, and the music plays on where it was.
Turning HQPlayer on as the output, or choosing a Roon zone, does not carry it over — for a
Roon zone, **Move here** does. When you turn on an HQPlayer of your network, what the box
plays goes on until you start something on HQPlayer: from version 1.1.0, it stops then.
**Before 1.1.0**, stop it yourself first, or you will not hear HQPlayer.

Switching is designed to be seamless. **MPD's output flips gapless** — no silence, and
a cast already playing keeps going on the new output. **AirPlay** and **HQPlayer Embedded**
are the exceptions: they restart to change output, and what plays through them stops. From
version 1.1.0, the app asks you first wherever you change it — here, on the **Pipeline** tab or
in **Config** —, and nothing moves if you cancel. **Before 1.1.0**, it asks only here, and only
for AirPlay. And when a switch does not take, the app tells you instead of pretending it
worked — it shows the reason and rolls back to the real state.

**The box starts again on the output you chose.** From version 1.1.0, its player comes back on
the last one you picked, here, on the **Pipeline** tab or in **Config** — or, if you wrote MPD's
configuration yourself, on the one it turns on. **Before 1.1.0**, a box with several outputs
could come back with none of them on, and play did nothing: pick your output again here, and the
music comes back. And from version 1.1.0, a player you had stopped stays stopped when you choose
its output: it plays there once you start it.

## Local DAC

The default: audio goes straight from MPD to the DAC attached to the box (USB, HAT,
HDMI, S/PDIF), bit-perfect with the volume at 100, and with no network round-trip.
This is the purest path and the one the guided setup wires up first.

A **HAT** — a DAC board stacked on a Raspberry Pi's GPIO header — is the one case that
needs a manual step before it can be selected: Linux does not detect it on its own. See
[9. Troubleshooting → My DAC is not in the output list](09-troubleshooting.md#my-dac-is-not-in-the-output-list-raspberry-pi-hat).

### DSD: as DSD, as DoP, or converted to PCM

A DSD track reaches your DAC in one of three ways. Once the track has played a couple of
seconds, the player says which, next to its format:

- **As DSD** — nothing more is shown: the format already says DSD. This needs a DAC that
  Linux can send DSD to as it is.
- **DoP** (*DSD over PCM*) — DSD wrapped in PCM words, which the DAC unwraps.
- **Converted to PCM** — MPD turned the DSD into PCM before sending it: what your DAC
  receives is no longer DSD.

DoP is off by default: DSD goes out as DSD when your DAC accepts it, converted to PCM
when it does not. Nothing reaches your DAC in a form it may not decode.

**The DoP switch.** For a DAC that decodes DoP but that Linux cannot send DSD to as it
is, open **Config → MPD**, turn on **Send DSD as DoP** under **DSD** in the **Guided**
view, then **Apply changes**. It is set on the output MPD plays on, without restarting
MPD, and takes effect the next time MPD opens your DAC: stop, then play again, to hear
it at once. Leave it off for any other DAC. With it on, DSD leaves as DoP whenever your
card takes its rate — even for a DAC that would take it as DSD — and a DAC that does not
decode DoP receives PCM full of markers instead of music.

- **A HAT never receives DSD as it is**: the Pi's pins carry PCM only. DoP passes if
  the board's chip decodes it, up to DSD128.
- **DoP needs twice the rate** of DSD sent as it is: on a card that stops at 384 kHz,
  DSD256 does not fit as DoP. MPD then sends it as DSD if your DAC accepts that, converted
  to PCM otherwise — and the player says which.
- **What the switch covers**: MPD, and what plays through it — your library, the
  streaming services, internet radio, and the box as a UPnP renderer. HQPlayer sets its
  DSD output on its own page (see [HQPlayer Embedded](#hqplayer-embedded)); AirPlay
  carries no DSD.

**The volume on DSD, when your DAC does not take DSD.** When none of the box's outputs takes
DSD as it is — a HAT on a Raspberry Pi, the built-in outputs of a computer, a USB DAC that
Linux cannot send DSD to as it is — and DoP is off, MPD converts DSD to PCM at the start of
its chain, before its volume. Your DAC receives PCM, as it would anyway, and the volume
control works on DSD tracks as on any other; the **Guided** view says so under **DSD**.
Turning on **Send DSD as DoP**, or choosing a DAC that takes DSD as the output, ends it and
restarts MPD: the music stops for a moment.

**Your DAC's volume during DSD.** Some DACs play nothing, or noise, when their own volume
is lowered while they receive DSD. So while your DAC receives DSD — as DSD or as DoP from
the box's own player or from HQPlayer, and as DSD from Roon — Audiogravi<sup>ty</sup> sets
your DAC's own volume to maximum, and puts it back when the DSD ends. When MPD converts the
DSD to PCM, your DAC's volume is put back as soon as the player shows **Converted to PCM**:
what your DAC receives is PCM.

DSD that Roon sends as **DoP** is not recognised: it reaches your DAC the way PCM does, and
your DAC's volume stays as you set it. If your DAC needs its volume at maximum for DSD, set
Roon to send it DSD as DSD rather than DoP, or turn the DAC's volume up yourself while you
play DSD.

If your DAC lowers DSD properly and you set your listening level with its volume, turn
this off:

1. Open **Config → MPD**, then the **Guided** view.
2. Under **DSD**, turn off **Full DAC volume during DSD**, then **Apply changes**.

<img src="images/ios-guided-dsd.webp" alt="The DSD settings of MPD's Guided view: Send DSD as DoP, off, and Full DAC volume during DSD, on, each with what it does" width="360" height="246">

It takes effect at once, even on a DSD track already playing, and stays with your DAC
whichever player sends it DSD. To check that your DAC lowers DSD properly, turn your
amplifier down first, play a DSD track and lower your DAC's volume: if the music stops or
turns to noise, turn the switch back on.

## Network UPnP renderers

Audiogravi<sup>ty</sup> is a **UPnP Control Point**: it discovers every renderer on your LAN —
network amplifiers, dedicated streamers, DLNA speakers (Marantz, Linn…) — and drives
them directly from the interface. Browse a source, hit **Play**, and the stream
reaches the renderer at **full resolution, bit-perfect**, without touching the
server's own audio path.

- The output selector switches between physical DAC outputs and network renderers. To
  find a renderer, open **Manage** and, under **Network speakers**, tap **Scan renderers**:
  tap one it finds to make it the output. In **Manage**, a **left-swipe** on a renderer
  removes it from the known list, once you confirm (a renderer still on the network simply
  reappears at the next scan).
- The renderer you selected says **Playing** or **Paused** while the music goes to it.
  Google Cast and AirPlay speakers do the same.
- A live **"Up next"** strip shows the track being loaded onto the renderer, and the
  **Queue** lists everything you sent to it: tap a track there to play it.
- **+** adds an album or a track at the end of what the renderer plays. When it plays
  nothing you sent — stopped from the app, or playing from another app — **+** starts it
  at once.
- **Stop the music on the renderer itself**, with its remote or its buttons, and it stays
  stopped. The **Queue** keeps your list: its play button starts the track it was on
  again, and a tap on another one plays that one.
- Transport (next / prev / pause / seek / volume) is routed through the renderer that
  owns the queue.
- You can **cast your local NAS/USB library** to a network renderer too, exactly like
  a streaming service.
- **The signal path** under the cover shows the way the music takes to the speaker. A
  track from Qobuz, Tidal, HIGHRESAUDIO or your library goes through the box: *Qobuz →
  Music Streamer*, then the network's icon in place of an arrow, then the speaker. A media
  server's track or a radio station goes to the speaker straight from where it is: the
  server or the station, the network's icon, the speaker. The box carries the name your
  chain gives it (**Pipeline → CONFIG**), and reads *This box* when the chain describes no
  box, or more than one.
- **Casting hands the room over.** What was playing on the box's own DAC stops as the
  speaker starts — one piece of music, in one place. The hand-over happens at the last
  moment, so a speaker that has left the network, or a streaming link that expires while
  it is being fetched, leaves what you were listening to playing rather than stopping it
  for nothing. Choosing the renderer while the box plays takes that music there, at its
  place (see [The output selector](#the-output-selector)).

> **A speaker that does not answer stops the play.** If the renderer you selected is
> asleep, off the network or still reconnecting — it then says **Unreachable** —,
> Audiogravi<sup>ty</sup> refuses the play and says so, rather than quietly sending the music out of the local DAC — the wrong
> room, with no explanation. Wake the speaker up, or pick another output. A renderer your
> router has given a new address is found again on its own.

> **Your box's own renderer.** Audiogravi<sup>ty</sup> advertises itself on the network (via
> upmpdcli) so other apps can cast *to* it. **Scan renderers**, in **Manage**, finds it
> too, greyed out: its line reads *UPnP · this device* and its address, and it says **Not
> selectable** — because playing on the box is what the **Local DAC** output already does.

> **Driving the box from another app.** Because Audiogravi<sup>ty</sup> advertises a standard
> UPnP renderer, any control point on your network can send music to it — **JPLAY** on
> iPhone, BubbleUPnP on Android, and others. The queue and the volume answer as they would
> from Audiogravi<sup>ty</sup> itself, and the player badges the track **External** so you can
> see the music was started elsewhere. Controllers that speak only **OpenHome**, such as
> Linn Kazoo, need `openhome = 1` in upmpdcli's configuration — editable from the **Config**
> tab.

## Google Cast speakers

Audiogravi<sup>ty</sup> also plays to speakers that support **Google Cast** — a Google Nest
speaker, an amplifier or a speaker *Chromecast built-in*.

1. Open **Manage**, at the top right of **Library → Outputs** — or with **New speaker?
   Search in Manage**, under its speakers. Under **Network speakers**, tap **Scan Cast
   speakers**.
2. The speakers found on your network appear below the button, by the name you gave them
   in the Google Home app. Tap one: it becomes the output, and joins the speakers of the
   **Outputs** tab, where a tap makes it the output again later.
3. Play an album, a playlist or a station as usual: the music goes to that speaker.

<img src="images/ios-cast-speakers.webp" alt="The Network speakers section of the Outputs tab: a UPnP renderer, its line reading UPnP and its address, then the Google Cast speaker Salon, reading Google Cast and its address, selected and playing, with Disconnect and its volume" width="360" height="238">

- **Disconnect**, on the selected speaker, stops it and makes the output marked under
  **This box** the output again. To have the music go on at the box, pick that output
  instead: it comes back at its place. Its **volume** is next to it: it is the speaker's own.
- **One network speaker at a time.** Choosing a Cast speaker sets aside the UPnP renderer
  you were playing to, and the reverse.
- The speaker plays the **whole list** you send it, track after track. **Up next**, the
  **Queue**, **+** and the transport work as they do with a UPnP renderer.
- **Stopped from another app** — Google Home, for example —, the speaker keeps your list.
  The play button of the **Queue** starts the track it was on again, a tap on another one
  plays that one, and what you add with **+** waits at the end. Once the list has played to
  its end, play starts it again from the first track, and **+** starts what you add at once.
- **Left paused**, the speaker closes by itself after a while, and shows stopped. Press
  play: the music goes on from where you paused it.
- **Formats.** The speaker plays what it can read. Your **Apple Lossless** files are
  converted to FLAC by the box on the way, without any loss. **DSD** is never sent to a
  Cast speaker: DSD tracks are left out of what you play — a message says how many —, and
  a list holding only DSD is refused, with the reason.
- In **Manage**, a **left-swipe** on a speaker removes it from the list, once you confirm —
  any but the one in use.

## AirPlay speakers

Audiogravi<sup>ty</sup> also plays to **AirPlay** speakers — a HomePod, an Apple TV, an
amplifier or a speaker that supports AirPlay, another Audiogravi<sup>ty</sup> box.

1. Open **Manage**, at the top right of **Library → Outputs** — or with **New speaker?
   Search in Manage**, under its speakers. Under **Network speakers**, tap **Scan AirPlay
   speakers**.
2. The speakers found on your network appear below the button, by their name. Tap one: it
   becomes the output, and joins the speakers of the **Outputs** tab.
3. Play an album, a playlist or a station as usual: the music goes to that speaker.

<img src="images/ios-airplay-speakers.webp" alt="The AirPlay speakers, each saying AirPlay 2 or AirPlay and its address: a HomePod selected and playing, with Disconnect and its volume, then four more, an Apple TV among them that asks for a code, and the line New speaker? Search in Manage" width="360" height="493">

Under each name, between what the speaker is — **AirPlay 2**, or **AirPlay** for an older
one — and its address, the box says what it asks for before it plays, if anything:

- **asks for a code** — an Apple TV, usually. Tap it: the *Pair with* window opens, and
  the TV shows a code on its screen. Type it and tap **Pair**. The box keeps the pairing,
  so the TV asks only once. If the code is refused, **Try again** has it show a new one.
- **asks for a password** — a speaker you set a password on. Type it in the *Password
  for* window and tap **Save**: the box keeps it, and gives it each time it plays there.
- **not supported** — the first Apple TVs, which the box cannot play to.

<img src="images/ios-airplay-pairing.webp" alt="The Pair with AD TV window: the field for the code shown on the TV, the note that the box keeps the pairing, Cancel and Pair" width="360" height="262">

Then:

- **Disconnect**, on the selected speaker, stops it and makes the output marked under
  **This box** the output again. To have the music go on at the box, pick that output
  instead: it comes back at its place. Its **volume** is next to it: the level the box plays at there, kept for the next time.
  A change made on the speaker itself does not show here. **Password** is there too for a
  speaker that asks for one, to give it again if you change it.
- **One network speaker at a time.** Choosing an AirPlay speaker sets aside the UPnP
  renderer or the Cast speaker you were playing to, and the reverse.
- **Up next**, the **Queue**, **+** and the transport work as they do with a UPnP
  renderer.
- **The box plays there itself.** It reads each track — from a streaming service, your
  library, a media server or a station — and sends the sound to the speaker, so the signal
  path always shows the box.
- **Quality.** The sound reaches the speaker without loss, in Apple Lossless. Apple's own
  speakers in AirPlay 2 — a HomePod, an Apple TV — receive up to 24 bits, at 44.1 or
  48 kHz depending on the track; other speakers receive CD quality, 16 bits at 44.1 kHz.
  A Hi-Res track is converted by the box on the way. **DSD** is never sent to an AirPlay
  speaker: DSD tracks are left out of what you play — a message says how many —, and a list
  holding only DSD is refused, with the reason.
- **When another device takes the speaker** — an iPhone that starts playing to it — the
  box stops and shows it stopped. Press play to take it back: the music starts again from
  the track it was on.
- **When a speaker refuses to play**, the box says why: a code or a password to give
  again — **Pair** or **Password** then appears on the selected speaker —, or a speaker
  busy with another device, to try again once it is free.
- Your box's own AirPlay receiver is not in the list: playing on the box is what its own
  output does.
- In **Manage**, a **left-swipe** on a speaker removes it from the list, once you confirm —
  any but the one in use. The box forgets its pairing and its password with it: found again
  by a scan, it asks for them again.

## The signal path, and the chain you describe

The **Pipeline** tab (Pro) draws the route your music takes, device by device: the box, the
converter, the amplifier, the speakers, and the cables between them. Audiogravi<sup>ty</sup>
detects everything that happens **inside** the box on its own — the services, the formats,
the outputs your hardware exposes. What it cannot detect is what sits *after* the box: no
machine can know that the optical cable goes to a Cambridge amplifier and then to a pair
of Harbeths.

That part is a description you write once, and Audiogravi<sup>ty</sup> **never changes it**.
A new box arrives with an example chain — a box, a converter over USB and optical, an
amplifier, speakers — meant to be replaced by yours. Open **Pipeline → CONFIG** to do it.
It is a text file, so a computer is the comfortable place to write one from scratch, but
it can be reached from a phone too.

> **Until it describes your gear, the signal path can look empty.** On a phone, the view
> draws a device only when audio is actually flowing through one of its declared
> connections, and the example chain declares USB and optical. A box playing through a
> **HAT board** — a converter mounted directly on a Raspberry Pi's connector — matches
> neither, so nothing lights up. The view says so, and names the output it found next to
> what your description declares: that is your cue to describe the real chain. On a
> larger screen the full graph still shows every device you declared, but none of them
> lights up either. See
> [9. Troubleshooting → The signal path is empty](09-troubleshooting.md#the-signal-path-is-empty).

## HQPlayer

HQPlayer — as the output, and its settings — comes with **Pro**. If you run **HQPlayer** on
your network, Audiogravi<sup>ty</sup> integrates with it three ways:

- **DSP remote** — change the interpolation **filter**, **noise shaper** and output
  **mode** on your HQPlayer instance from the interface, under the **DSP** button of the
  HQPlayer card in **Outputs**. The HQPlayer itself is picked in **Manage** (see
  [Choosing your HQPlayer](#choosing-your-hqplayer) below). If you use more than one
  HQPlayer, each keeps the filter, noise shaper and mode you chose for it.
- **Volume** — the HQPlayer card shows HQPlayer's volume, in dB, and its slider changes
  it, whether HQPlayer plays through the box or not. The slider covers the range set in
  HQPlayer's own settings, **Volume min** to **Volume max**: to cap the volume, lower
  **Volume max** there. If HQPlayer's volume is fixed in its settings, the card shows the
  level without a slider. While HQPlayer plays through the box, the player's volume
  control sets it too, over the same range.
- **NAA endpoint** — the box can run HQPlayer's Network Audio Adapter so HQPlayer
  streams to it and out to your DAC.
- **As your output** — the **Use as output** switch on the HQPlayer card sends your
  library through HQPlayer's DSP engine instead of straight to the local DAC.

HQPlayer can also run on the box itself: see [HQPlayer Embedded](#hqplayer-embedded) below.

Audiogravi<sup>ty</sup> reads the identity of the HQPlayer it connects to — Desktop or
Embedded, its engine, and which **major version** it runs — and shows it on the card. That
version matters: HQPlayer 5 talks to a **NAA 5**, HQPlayer 6 to a **NAA 6**, and a
mismatched pair plays nothing. So the NAA offered in **Audio Software** follows the
HQPlayer you are connected to rather than the line already on the box, and both the **Use
as output** switch and playback itself refuse a pair that cannot work, naming the two
versions instead of letting the music fail without a word.

### Choosing your HQPlayer

1. Open **Manage**, at the top right of **Library → Outputs**. While none is chosen, the
   HQPlayer card of **Outputs** leads there too.
2. Under **HQPlayer**, tap **Scan network**: the HQPlayers found on your network are listed,
   each with its address. Tap the one to use.
3. An HQPlayer on another subnet is out of the scan's reach: type its address in the field
   instead, and tap **Connect**.

**Manage** then shows the HQPlayer chosen. **Forget** stops what it is playing and sets it
aside, with the filters, noise shapers and modes you chose: the box plays through its own
outputs again.

### Use as output

<img src="images/ios-hqplayer-output.webp" alt="The HQPlayer card: HQPlayer Desktop and its version, its address, its output mode and rate, the Use as output switch turned on, its volume at -6.0 dB with a slider, and the DSP button" width="360" height="206">

With the switch on, playing an album routes it to HQPlayer, which processes it and
sends it back to your DAC through the NAA. The player badges the track with where the
music actually comes from — **Library** — and the signal path shows the full chain, with
HQPlayer under the name it gives itself: *Library → HQPlayer Desktop*, then the network's
icon — the music crosses your network to reach the box —, then *HQPlayer NAA → your DAC*.
HQPlayer is a **processor** in that chain, not the source of the music. While the music
goes through it, its card says **Playing** or **Paused**; it says **Unreachable** when the
box cannot reach HQPlayer.

The setting lives **on the box, not in your browser**: turn it on from your phone and
your laptop shows it on too. Turning it off releases the sound card so local playback
works again immediately.

From version 1.1.0, **HQPlayer's logo** stands in the top bar, before the Library button, for
as long as the switch is on — on every page, and even while nothing plays. Tap it to come to
this card.

**Playback starts without making you wait.** A heavy processing chain can take half a
minute to produce its first note — upsampling a DSD album, for instance — so
Audiogravi<sup>ty</sup> does not hold your tap while it checks. It watches in the background,
and if no sound actually comes out it tells you under the output, a few seconds
later. A track that plays normally shows nothing: silence there means it worked.

**A long list starts on its first track.** HQPlayer opens every track before it accepts it,
which takes minutes for a playlist of several hundred. So the first track plays as soon as
HQPlayer has it, and the others join it while the music goes on. The **Queue** lists them
all from the start. Tap one that is still on its way, and the list starts again from it: the
tracks above it leave the queue.

Audiogravi<sup>ty</sup> refuses to turn the switch on when nothing would come out — no HQPlayer
configured, or its NAA not running on the box — and tells you which of the two is
missing rather than sending your music into silence.

**You are told what HQPlayer kept.** HQPlayer can accept a track and then drop it without
saying so — a file it cannot reach, or cannot decode. As it sends music,
Audiogravi<sup>ty</sup> reads HQPlayer's playlist back: the tracks that did not make it leave
the **Queue**, and the others play. Once the whole list is sent, a message names the missing
ones, once on each of your devices — on a phone that was asleep, when you open the app
again. A play HQPlayer kept nothing of is refused, and adding to the queue tells you when a
track was lost.

**What the player shows while HQPlayer is your output.** The progress bar works: it knows
how long the track is, it advances, and you can drag it to move around inside the track —
HQPlayer is asked to jump, exactly as your local output would be. This holds track by
track through an album. From version 1.1.0, you can also go back in an MP3, and move in a
Tidal track you play for the first time, a few seconds in, once the box has the whole of it:
HQPlayer then opens the track again, with about a second of silence. The **Queue** lists the
tracks you sent to HQPlayer — tap one to play it —, and the full-screen player shows the one
that comes next.

The title, the artist and the cover follow the track too, all the way through an album —
as long as the album was started from Audiogravi<sup>ty</sup>. Two cases show no title,
and both are cases where it cannot know what is playing:

- Playback you started from **HQPlayer's own remote**. You get "processor active" and
  the format.
- A playlist **changed inside HQPlayer** while Audiogravi<sup>ty</sup> was playing to
  it: labelling stops rather than putting your album's titles on someone else's tracks.

**Internet radio shows the station, not the song.** A station announces its current track
inside the audio stream, and through HQPlayer it is HQPlayer that receives that stream.
So a radio played this way shows the station and its logo, where the same station on your
local output shows the song — or, for a station that names none, its own name.

### What can and cannot go through HQPlayer

One question decides it: **what format the track is in**. Every source
Audiogravi<sup>ty</sup> can play reaches HQPlayer, so where the music comes from makes no
difference.

**Which sources reach HQPlayer:**

| Source | Through HQPlayer |
|---|---|
| Your local library | **Yes** |
| Internet radio | **Yes** |
| A UPnP media server (MinimServer, Plex…) | **Yes** |
| Qobuz, Tidal, HIGHRESAUDIO | **Yes** |
| Roon | Not applicable — a Roon zone is its own output chain |

They all get there the same way: Audiogravi<sup>ty</sup> hands HQPlayer a web address on
your own network and HQPlayer fetches the music itself. For **Qobuz** and **HIGHRESAUDIO**
that address redirects straight to the service's servers, so your box hands over an address
and steps aside — it never carries the music. **Tidal** is the one exception: it delivers
its audio in a form that has to be converted first, so that stream does pass through the
box. Nothing is re-encoded either way; the audio is bit-for-bit what the service sent.

If a firewall stands between HQPlayer's computer and the box, it must let HQPlayer reach the
box on ports **8000** and **8010**: radio stations come from the second and, from version
1.1.0, your MP3 files and Tidal tracks too.

> **Keep Tidal on a lossless quality.** Its lower quality settings (HIGH, LOW) produce no
> sound at all — on every output, not only through HQPlayer. With HQPlayer as your output
> you are told so before the album starts, and the same applies to an album Tidal does not
> publish in lossless.

**Which formats HQPlayer decodes:**

HQPlayer plays **FLAC, WAV, AIFF, WavPack, MP3, DSF and uncompressed DFF**, and
**cannot decode** anything else — AAC, ALAC, M4A/MP4, OGG/Opus, APE, WMA, AC3/E-AC3,
DTS, Musepack, TAK, TTA, Shorten, Speex, AMR, MKA/WebM, AIFC, nor DST, the compressed
flavour of DFF.

**You do not have to think about this.** When a track is in a format HQPlayer cannot
read, Audiogravi<sup>ty</sup> converts it to FLAC as it hands it over — an ALAC album in
your library, an M4A track your media server publishes, a station broadcasting in AAC.
The conversion is lossless and your own files are never touched: what is converted is the
copy going out. You can still move inside a converted track, exactly as you would in any
other. Nothing to set up, and nothing to notice beyond a couple of seconds before an album
starts.

**DSD is the exception, on purpose.** Turning DSD into PCM would change the music itself,
so Audiogravi<sup>ty</sup> never does it silently: a DST-compressed DFF is refused, with
the reason. The same holds for an address Audiogravi<sup>ty</sup> only passes on to
HQPlayer without carrying the audio — there is nothing for it to convert. To hear one of
those, play it on the local output: turn **Use as output** off.
Speex and AMR, two formats made for speech rather than music, are not converted either:
they are refused the same way, with the reason.

> **The same file can be named two ways.** M4A and MP4 are one container under two
> names, and media servers disagree: MinimServer publishes a track as `.m4a`, Plex
> publishes the very same file as `.mp4`. It is one format, not two problems — and both
> are converted the same way.

This matters most for **internet radio**, where many Hi-Res stations broadcast in AAC —
those stations play through HQPlayer like any other, converted as they arrive.

> **One output at a time.** HQPlayer and a network renderer cannot both be your
> output. If both are selected, Audiogravi<sup>ty</sup> asks you to turn one off instead of
> guessing which device you meant.

## HQPlayer Embedded

HQPlayer can also run **on the box itself**. HQPlayer Embedded is the version of HQPlayer
that Signalyst, its maker, publishes for a machine without a screen: you set it up from a
web page, and the processing happens on the box, next to your DAC, with no computer to
keep on. It needs a licence from Signalyst. In Audiogravi<sup>ty</sup> it comes with **Pro** —
as the output, and its settings — like HQPlayer on your network.

> **Without a licence, it runs for 30 minutes at a time.** Signalyst lets you try HQPlayer
> Embedded before buying one, and that trial stops 30 minutes after HQPlayer Embedded
> **starts** — whether or not you played anything meanwhile. It keeps running but stops
> taking commands, so Audiogravi<sup>ty</sup> shows it as unavailable and the music stops.
> Restart it from the **Services** tab, lower its volume if your version is older than 1.1.0,
> start your music again, and you have another half hour. A licence from Signalyst removes
> the limit. See
> [9. Troubleshooting → HQPlayer Embedded stops after half an hour](09-troubleshooting.md#hqplayer-embedded-stops-after-half-an-hour).

**Installing it.** HQPlayer Embedded has a card in **Audio Software**; if your box cannot
run it, the card says why.

1. Click **INSTALL**.
2. **Choose the version** your licence covers — Signalyst publishes several side by
   side. A version your box cannot run is listed with the reason, and cannot be chosen.
3. **Read Signalyst's licence**, then tick *I have read and accept the terms above*.
4. **Note down the password** shown under *Web interface password*: you need it to open
   HQPlayer's web page, and Audiogravi<sup>ty</sup> does not keep it. You can type your own
   instead.
5. Click **Install**. Once it is done, HQPlayer Embedded is running.

<img src="images/ios-hqplayer-embedded-install.webp" alt="The install window of HQPlayer Embedded: the version to install, the 30-minute limit without a licence key, the password for its web page, and Signalyst's licence" width="360" height="778">

**Choosing its output.** HQPlayer Embedded has no output after installation and plays
nothing until you give it one. Until then, Audiogravi<sup>ty</sup> sends it nothing to play and
tells you so when you start an album or a station, and its card in **Library › Outputs** reads
**No output**. Choose it in Audiogravi<sup>ty</sup>, as for any player on the box:

1. Open **Config** and click **EDIT CONFIG** on the **HQPlayer Embedded** tile.
2. In **Guided**, under **Audio output**, pick the output your DAC is connected to, then
   click **Apply changes**.

<img src="images/ios-hqplayer-embedded-output.webp" alt="HQPlayer Embedded in the Config tab: the Guided view, with the audio output to choose and the Apply changes button" width="360" height="424">

The tile then shows **CONFIGURED** and the output. Only the output changes: HQPlayer's
other settings stay as they are, which is why there is no *Reset to default* for it. If
HQPlayer Embedded is running, it restarts to take the new output. That takes a few seconds and
stops what is playing. From version 1.1.0, the app asks you first; its volume and its filters
come back as they were; and if another program is using that output, a message names it, and
nothing changes.

**Its web page.** HQPlayer's own settings, its filters, modulators and DSD rate among them,
are set on its web page. The quickest way there: open **Manage**, at the top right of
**Library → Sources**, and under **HQPlayer** click **WEB UI** — it opens in a new tab. The
button is there whenever HQPlayer Embedded runs on your box, even while its card in
**Outputs** says it is **Unreachable**, which is when you are most likely to need it. Otherwise, type
`http://<your box>:8088` in your browser — your box's address followed by `:8088`.

Sign in as **`hqplayer`** with the password noted at the install. You can change it there
too; it asks for the current one. Lost it? See
[9. Troubleshooting → Locked out of HQPlayer Embedded's web page](09-troubleshooting.md#locked-out-of-hqplayer-embeddeds-web-page).

**Its DSD rate, before the first play.** HQPlayer Embedded comes set to DSD256. If your DAC
plays DSD but not that high — its specifications say how far it goes — lower it before
playing anything:

1. On its web page, open **Configuration**.
2. Under **SDM settings**, set **Rate limit** to the highest DSD rate your DAC converts:
   2822400 for DSD64, 5644800 for DSD128, 11289600 for DSD256.
3. In the same section, leave **Bit rate** on **Auto**, or set it to a rate your DAC
   converts: when it is set, that is the rate HQPlayer Embedded uses.

A DAC does not say which DSD rates it converts, and some accept one they cannot handle:
they hiss instead of playing — see
[9. Troubleshooting → The DAC hisses instead of playing](09-troubleshooting.md#hqplayer-embedded-the-dac-hisses-instead-of-playing).
The **Samplerate** list on its main page changes the rate only until HQPlayer Embedded
restarts.

**Switching to it.** Two profiles run it. Both stop the NAA, Roon Bridge and UPnP Bridge,
so that HQPlayer has your DAC to itself:

- **MPD + HQPlayer Embedded** keeps MPD running beside it: your own music library plays
  through HQPlayer Embedded, as well as everything else.
- **HQPlayer Embedded** stops MPD too: streaming services, internet radio and media servers
  play through it, but not your own library. HQPlayer is then the only player left: if you
  had turned **Use as output** off, this profile turns it back on.

Any other profile switches back, except AirPlay's and Roon Server's, which start their own
service alongside whatever is playing. The NAA and HQPlayer Embedded can both be installed: the profile you choose
decides which one plays. On a box without HQPlayer Embedded, both profiles show as
**UNAVAILABLE** until you install it — or not at all on a box it cannot run on.

**Playing music.** While HQPlayer Embedded runs, Audiogravi<sup>ty</sup> plays through it:
what you start from the **Library** goes to HQPlayer Embedded, and from it straight to your
DAC. The HQPlayer card in **Library → Outputs** shows **This box**, with **Use as output**
on. An HQPlayer you had chosen on your network is kept: when HQPlayer Embedded stops, the
card returns to it, with its own **Use as output** setting. **Manage** shows the box's own
as **This box** too, and names the HQPlayer that comes back when it stops: **Forget** there
drops that one. The formats HQPlayer cannot decode are converted here too — see
[What can and cannot go through HQPlayer](#what-can-and-cannot-go-through-hqplayer).

**Check its volume the first time.** HQPlayer Embedded comes set to -3 dB, close to full
volume: lower it on the card before you play for the first time. From version 1.1.0, it then
keeps your volume: whenever it starts again — with the box, with a profile, or restarted from
**Services** —, and when you save its settings on its web page, it is back within seconds at
the volume it had, or at the one of those settings if that is lower. **Before 1.1.0**, it
starts at the volume of its own settings every time: lower it before you play.

<img src="images/ios-hqplayer-embedded-card.webp" alt="The HQPlayer card while HQPlayer Embedded runs: This box with its output mode and rate, Use as output turned on, the HQPlayer chosen before kept for when it stops, its volume at -3.0 dB with a slider, and the DSP button" width="360" height="287">

**Playing without it.** Turn **Use as output** off on that card, and your music goes straight
to your DAC again, through MPD. HQPlayer Embedded is not stopped: it keeps running without
sound, so nothing sent to it is heard meanwhile, whether from Roon or from HQPlayer's own
remote. Turn the switch back on, and HQPlayer has your DAC again, with its filters and its
volume as you left them. Each way takes a few seconds — the card says **Applying…** — and
stops what is playing. The box remembers your choice when it restarts.

- **If MPD is stopped**, nothing can play on your DAC while the switch is off, and the card
  says so. Start MPD in **Services**, or turn the switch back on.
- **If another program is using your DAC** (Roon Bridge, for example) when you turn the switch
  back on, a message names it, and nothing changes. Stop that program in **Services**, then
  turn the switch on again.
- **On the Starter Edition**, the card has a padlock. If HQPlayer was left without sound,
  **Turn HQPlayer back on** appears under it.

**If something did not go through.** When HQPlayer Embedded is installed but a step after
that could not be done, the result says **Install Incomplete** and what is left to do. If
its password could not be set, the card shows **Set pwd**: click it to set one.
HQPlayer then restarts, so anything it is playing stops for a moment.

**Updating and removing it.** **UPDATE** brings the latest release of the version you
chose, and never moves you to another one. To change version, uninstall it and install it
again. A plain **UNINSTALL** keeps HQPlayer's settings and password, and a reinstall finds
them again. To erase them too, tick *Also delete its settings and data* — keep a copy of
your licence first, as this cannot be undone.

## Roon

Roon comes with **Pro**. Audiogravi<sup>ty</sup> connects to your **Roon Core** for metadata and
transport — so a Roon zone can sit alongside your other outputs in the same interface. The
Core can be on another machine, the box then running **Roon Bridge** to be one of its outputs;
or on the box itself, with **Roon Server**.

**Setting it up.** Nothing to configure on the box, and no file to edit:

1. **Install Roon Bridge**, or **Roon Server**, from the **Audio Software** page, and leave it
   running. Either one tells Audiogravi<sup>ty</sup> that Roon belongs on this box — it then
   looks for your Core by itself. You do not need to know your Core's address, and its port
   is fixed by Roon, so there is nothing to set for either. One of the two is enough, and
   they cannot share a box: Roon Server already contains Roon Bridge. Roon makes no Roon
   Server for a Raspberry Pi.

2. **Authorize the extension in Roon.** Open Roon (the desktop or mobile app connected to
   your Core) → **Settings → Extensions**. An extension named **“Audiogravity”** appears
   in the list — click **Enable** next to it. That's the one-time authorization, and the
   only thing that grants Audiogravi<sup>ty</sup> any access: Roon hands it a token, the box
   stores it, and it reconnects on its own afterwards (no need to re-authorize on restarts).

> Until you click **Enable** in Roon (step 2), the connection stays unauthorized and Roon
> data won't appear. **With Roon as the source, Library → Outputs says where you are**, in
> place of the zones: whether Roon Bridge or Roon Server is running here, whether a Core is answering,
> whether the extension is still waiting for you — with the name to look for — or how many
> zones are connected. Once you have clicked Enable, *I have enabled it* checks again
> straight away.

**Roon Server on the box.** From version 1.1.0, it has its tile in the **Services** tab, to
start, stop and restart it, and a **Roon Server** profile, which starts it and stops nothing.
No other profile stops it, since it is Roon's core for every room of the house: to stop it, use
**STOP** on its tile, or the **Stop All** profile.

**If the Core cannot be found.** On a network where the search cannot reach it — a Core on
another segment, or a router that blocks the broadcast — name it in
`/opt/audiogravity/core/.env` and restart the core:

```text nocopy
ROON_CORE_HOST=192.168.1.50    # the IP of the machine running Roon Core
```

An address that answers is used straight away; one that does not is not a dead end, the
search still runs.

**When your Core stops or restarts.** Its zones leave the list within seconds, and the player
no longer shows its track. The box then looks for your Core by itself: after 20 seconds, then
less and less often, up to every 15 minutes — every 10 seconds at most when Roon plays on the
box. To have it look at once, open **Library → Outputs** with Roon as the source.

**Which zone the player shows.** The one you picked under **Library → Outputs**, playing or
not, or the one you last played an album in — even in another room: the player and the
**Pipeline** then name that room rather than your converter. When music starts on this box
while that zone is not playing, the player goes to the box; your next album still goes to the
zone you picked. If you picked none, the player shows the zone on this box's converter. Another
room's zone is never shown unless you picked it.

**Moving within a track.** In the full-screen player, the progress bar follows a Roon track
second by second, and a tap or a drag on it moves the track to that point. Roon decides it
zone by zone: where it does not allow it, the bar follows the track but cannot be dragged.

## AirPlay

The box can act as an **AirPlay receiver** (shairport-sync) — stream to it from an
iPhone, iPad or Mac, and it plays through the same output chain, with the same
now-playing readout. In **Library → Sources**, it is **AirPlay**, under **Received by the
box**: when it says **Off**, a tap opens the **Services** tab on it, where **START**
switches it on (see [5. Library & streaming](05-library-streaming.md#received-by-the-box)).

To move within a track, use the iPhone, iPad or Mac that is sending it: AirPlay does
not let the box do it, so the progress bar follows the track but cannot be dragged.

To play *from* the box to an AirPlay speaker, see [AirPlay speakers](#airplay-speakers).

## Seeing the whole chain

The **Audio Pipeline** view (Pro) draws your entire signal chain as a live graph —
controller → server → streamer → converter/amp → output. Animated particles mean audio
is flowing, and a link takes the colour of the service carrying the stream — **LEGEND**
shows which is which. A **FULL RES** badge marks the cable to your converter when it
can carry, untouched, the format the box is sending.

Beside the graph, the controls zoom (**FIT** frames the whole chain), **RESET** the
layout, and show or hide the **LEGEND**, a **MINIMAP** and the **NETWORK** links. Two
switches, off by default, add your idle **analog sources** (turntable, tuner…) and the
**controllers** — the phones and apps that drive the box.

When the music goes to a **network speaker** — a UPnP renderer, a Google Cast or an
AirPlay speaker — the chain ends with it: the speaker appears under your converter,
reached from the box over the network, and the list shows its card with what it plays. A
station or a media server's track goes to a UPnP or Cast speaker straight from where it
is, so the link from the box stays still; to an AirPlay speaker, the box sends everything
itself.

<img src="images/ios-pipeline-network-speaker.webp" alt="The Pipeline on a phone while a Google Cast speaker plays: the card of the stream, Google Cast and the local library, then the chain from the Music Streamer over Cast to the speaker Salon" width="360" height="409">

Beside the graph — under it in a narrower window — the same chain reads as a list: one
card per stream, with the chain it takes and, for a service that can be steered, pills
to send it to another output (USB, optical, HDMI…). Under the list — beside it in a
narrower window — **Audio events** notes when a source starts or stops playing, and each
new track — while the view is open on a computer. On a phone, the list is what the tab
shows.

<img src="images/ios-signal-chain.webp" alt="The Audio Pipeline on a phone: the Now Playing card, the output steering pills, and the signal chain from the streamer through the DAC and the amplifier to the speakers" width="360" height="780">

The graph is drawn from a map you own, **`audio-topology.json`** — see
[7. Administration → Audio topology](07-administration.md#audio-topology-signal-chain-map)
to edit it, and the same section for the tuning that keeps this path clean.
