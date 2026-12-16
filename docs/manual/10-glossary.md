# 10. Glossary

The terms this manual (and the audiophile world) takes for granted — two lines each.

**AirPlay** — Apple's streaming protocol. The box *receives* AirPlay (via
shairport-sync): your iPhone or Mac streams to it like to any AirPlay speaker. It also
*sends* it: it plays to AirPlay speakers — see
[6. Outputs & engines](06-outputs-engines.md#airplay-speakers).

**ALSA** — the Linux kernel's audio layer. "ALSA device" = a sound card output as
the OS sees it; Audiogravi<sup>ty</sup> resolves your DAC to one automatically.

**Bit-perfect** — the audio samples reach the DAC exactly as stored in the file: no
resampling, no mixing, no volume recalculating them. The MPD configuration the guided
setup writes is bit-perfect with the volume at 100 (a 16-bit file reaches the DAC
padded to 24 or 32 bits, its values unchanged), except on a DAC that accepts 16 bits
only; below 100, the volume recalculates every sample. AirPlay is not bit-perfect: it
adds or drops a sample now and then to stay in time with the sender.

**Control point** — the UPnP role that *drives* playback on another device.
Audiogravi<sup>ty</sup> is a control point when it casts to a network renderer.

**DAC** — Digital-to-Analog Converter, the component that turns the digital stream
into the analog signal your amplifier plays. USB, HAT, HDMI or S/PDIF-attached.

**DoP** — *DSD over PCM*: DSD wrapped in PCM words that the DAC unwraps, for a DAC that
decodes DoP but that Linux cannot send DSD to as it is. Off unless you turn it on, in
MPD's Guided view; see [6. Outputs & engines → DSD](06-outputs-engines.md#dsd-as-dsd-as-dop-or-converted-to-pcm).

**DSD** — Direct Stream Digital, the 1-bit high-rate format of SACD lineage
(DSD64/128/256…). While a DSD track plays on the box's own output, the player's volume
has no effect on it: the player shows a **DSD lock** in its place, and your DAC's own
volume is set to maximum until the DSD ends. On a box whose DAC does not take DSD, MPD
converts it to PCM before the volume, which then works on it; see
[6. Outputs & engines → DSD](06-outputs-engines.md#dsd-as-dsd-as-dop-or-converted-to-pcm).

**Engine** — the software that actually renders audio on the box: MPD, shairport-sync
(AirPlay), Roon Bridge, HQPlayer NAA, HQPlayer Embedded. Audiogravi<sup>ty</sup> conducts
engines; it doesn't replace them.

**FLAC** — the lossless compressed audio format most hi-res catalogues use. Lossless
= decodes to the exact original samples.

**Gapless** — playback (or an output switch) with no silence inserted between
tracks — essential for live albums and continuous mixes.

**Hi-Res** — better-than-CD resolution: more than 16-bit / 44.1 kHz, typically
24-bit at 96 or 192 kHz. The player's **HI·RES** badge appears from 88.2 kHz; a DSD
track shows its DSD rate instead, and a lossy stream never earns it.

**HQPlayer Embedded** — HQPlayer installed on the box itself, playing straight to your DAC
instead of running on a computer that sends its sound to the box through a NAA. Its output
is chosen in Audiogravi<sup>ty</sup>, its other settings on its own web page. See
[6. Outputs & engines](06-outputs-engines.md#hqplayer-embedded).

**Lossy** — a compressed format that leaves part of the sound out to take less room:
MP3, AAC, Ogg, Opus. It has no bit depth, so the player shows *Lossy* in its place, and
it never earns the **HI·RES** badge, whatever its sample rate.

**MPD** — Music Player Daemon, the core playback engine: it plays your local
library and carries Qobuz, Tidal, HIGHRESAUDIO and internet radio.

**mDNS / Bonjour** — the LAN protocol devices use to announce themselves (AirPlay,
`.local` hostnames). Needs multicast to work — see
[9. Troubleshooting](09-troubleshooting.md#the-box-doesnt-appear-as-an-airplay-speaker).

**NAA** — HQPlayer's Network Audio Adapter: the box receives HQPlayer's processed
stream and hands it to the DAC, keeping the heavy DSP on another machine.

**Passkey** — password-less login credential bound to a device (Face ID, Touch ID,
hardware key) via the WebAuthn standard. Requires HTTPS and the box's name, never its address.

**PCM** — Pulse-Code Modulation, the "normal" digital audio representation (CD,
FLAC, streaming). Contrast with DSD.

**Output** — where the sound physically comes out: your local DAC, or a network
speaker. Not to be confused with the *player* that drives it (MPD, AirPlay…) — a DAC
does not take a "pause" command. Only one output carries the music at a time.

**Processor** — a step that *transforms* the audio between the source and the output,
without being either. **HQPlayer** is the processor in an Audiogravi<sup>ty</sup> chain: the
music still comes from your library, and still ends at your DAC.

**PWA** — Progressive Web App: the Audiogravi<sup>ty</sup> interface installed from
the browser onto your home screen, running fullscreen like a native app.

**Renderer** — the UPnP role that *plays* audio. Network amplifiers and streamers
are renderers; the box itself is one too (via upmpdcli) so other apps can cast to it.
In Audiogravi<sup>ty</sup> a renderer is an **output**: what you cast keeps its own identity
(Qobuz, your library…) and the renderer is where it comes out.

**Sample rate / bit depth** — how often the signal is measured (44.1–384 kHz) and
how finely each measurement is stored (16/24/32-bit). Shown live in the hi-fi
readout.

**S/PDIF · TOSLINK** — the coaxial (electrical) and optical variants of the same
consumer digital-audio link between box and DAC.

**UPnP / DLNA** — the LAN protocol family for media discovery and playback:
media **servers** expose libraries (e.g. MinimServer), **renderers** play, control
points conduct.

**upmpdcli** — the bridge that presents MPD as a UPnP renderer, letting other apps
cast to the box.

**Vault** — HIGHRESAUDIO's name for the albums you have **bought** from them, as
opposed to the ones you stream on a subscription. They play in full without being
downloaded, and they remain yours whether or not a subscription is running. In
Audiogravi<sup>ty</sup> the Vault is a shelf of its own on the HIGHRESAUDIO source.
