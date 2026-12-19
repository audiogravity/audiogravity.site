<p align="center">
  <img src="assets/ag-image_black.webp" alt="Audiogravity" width="600" />
</p>

<p align="center">
  <strong>Audiogravi<sup>ty</sup> is a streamer. <em>A conductor, not a soloist.</em></strong>
  <br/>
  An app installed from the browser on iOS and Android (PWA) to pilot every audio engine your streamer runs —<br/>
  MPD, Roon, HQPlayer, AirPlay, UPnP — all the way down to the RT kernel.
  <br/><br/>
  <a href="https://audiogravity.app"><strong>audiogravity.app →</strong></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/version-1.1.0-blue" alt="Version" />
  <img src="https://img.shields.io/badge/platform-DietPi_x86__64_%7C_aarch64-green" alt="Platform" />
  <img src="https://img.shields.io/badge/ui-MIT-green" alt="UI License" />
  <img src="https://img.shields.io/badge/core-proprietary-lightgrey" alt="Core License" />
  <img src="https://img.shields.io/badge/tests-12784_passing-brightgreen" alt="Tests" />
</p>

<p align="center">
  <a href="#features">Features</a> ·
  <a href="#architecture">Architecture</a> ·
  <a href="#requirements">Requirements</a> ·
  <a href="#editions">Editions</a> ·
  <a href="#quick-install">Install</a> ·
  <a href="#updating">Updating</a> ·
  <a href="docs/manual/">Manual</a> ·
  <a href="#the-audiogravity-ecosystem">Ecosystem</a> ·
  <a href="#support">Support</a> ·
  <a href="#license">License</a>
</p>

---

## Features

<table>
  <tr>
    <td width="50%">

**Audio Control**
- Unified transport across MPD, Roon, HQPlayer NAA, AirPlay and UPnP
- UPnP Control Point — discover and cast to any network renderer (amplifiers, streamers, DLNA speakers) at full resolution, bit-perfect, with a live "Up next" queue
- UPnP renderer mode via upmpdcli — drive Audiogravi<sup>ty</sup> from any UPnP control point (JPLAY, BubbleUPnP, mconnect); OpenHome controllers such as Kazoo once enabled in the upmpdcli config
- Fullscreen Now Playing — cover art, seekable progress bar, transport controls, album tracklist, multi-source swipe, dynamic background; on a phone held sideways, everything on one screen
- VU meters — two needles in place of the cover, in step with what the DAC plays, and a showcase mode that gives them the whole screen
- HQPlayer DSP remote — filter, shaper, output mode, volume with auto-discovery
- HQPlayer as the output — the desktop application or HQPlayer Embedded, on the box or on another computer with the box as its NAA; Qobuz, Tidal and HIGHRESAUDIO stream through it
- Output steering — USB, Toslink, HDMI
- One-tap profile scenarios (switch entire audio chains instantly)
- DSD protection — your DAC's own volume at full while it receives DSD, from any player
- Sleep timer
- Never a silent failure — when a track will not play, the reason is named: the sound card held by another player, a format HQPlayer cannot decode, a speaker that does not answer

</td>
    <td width="50%">

**Library & Radio**
- High-resolution browsing — Roon, MPD, MinimServer, Qobuz, Tidal, HIGHRESAUDIO
- Cast your local NAS / USB library to a network UPnP renderer, just like the streaming services
- Qobuz Hi-Res streaming up to 24-bit / 192 kHz — favourites, purchases, new releases, editorial playlists, and your own playlists, created and edited from the app
- Tidal streaming — Hi-Res FLAC up to 24-bit / 192 kHz — Favorites, New Releases, Charts, Editorial playlists, your own playlists, in-track seek
- HIGHRESAUDIO streaming — FLAC at each album's own resolution — Favorites, the Vault (your purchases, played even without a subscription), Categories, Charts, editorial playlists and your own, created and filled from the app, Labels, Genres, and a search by artist, composer, label, year, audio format and mood
- Internet radio — Radio Browser, custom stations, favourites, and a filter for the stations that stream lossless
- UPnP server auto-discovery & browsing
- Listening history — time listened per day or month, sources, outputs, sound quality, genres, most played artists, albums and tracks; kept on the box

</td>
  </tr>
  <tr>
    <td>

**System & Performance**
- Live signal-path visualisation of your entire Hi-Fi chain
- Config editor — diff preview, backups, conditional restart (available on every edition)
- RT scheduling, CPU pinning, per-core governor control — via systemd drop-ins
- µs-scale latency benchmarks from the browser
- Service monitoring — live CPU, memory, network and disk, each with a sparkline of its recent values
- Audio device inventory (ALSA cards, USB DACs)
- Guided audio setup — auto-detect DAC + library, generate minimal MPD / AirPlay / UPnP configs in a couple of clicks, MPD's bit-perfect at full volume
- One-click self-update — update to the latest release from the browser, no terminal (health-checked, automatic rollback)
- Audio software manager — install, update, configure
- Admin terminal — interactive shell in the browser

</td>
    <td>

**Security & Access**
- WebAuthn / passkeys login
- Multi-user with role-based access (admin, user, guest)
- Push notifications (iOS, Android, desktop)
- PWA-installable on iOS and Android
- No cloud account — fully self-hosted

</td>
  </tr>
</table>

> **Note:** Qobuz, Tidal and HIGHRESAUDIO streaming require an active subscription to their respective services — [Qobuz Studio or Sublime](https://www.qobuz.com) · [Tidal](https://tidal.com) · [HIGHRESAUDIO](https://www.highresaudio.com). Audiogravi<sup>ty</sup> does not provide access to these services. Qobuz, Tidal and HIGHRESAUDIO, and their respective logos, are trademarks of their respective owners; Audiogravi<sup>ty</sup> is not affiliated with, endorsed by, or sponsored by them.

## Architecture

Audiogravi<sup>ty</sup> doesn't replace the engines audiophiles trust — it **orchestrates** them across five layers of your streaming stack:

| Layer | What | Audiogravi<sup>ty</sup>'s role |
|-------|------|---------------------|
| **5 · Interface** | Browser · phone · tablet · PWA | Owns |
| **4 · Orchestration** | Source switching · transport · volume · UPnP renderer control · monitoring | Owns |
| **3 · Content sources** | NAS · Qobuz · Tidal · HIGHRESAUDIO · internet radio · MinimServer | Connects |
| **2 · Audio engine** | MPD · Roon Bridge / Server · HQPlayer Embedded / NAA · AirPlay · upmpdcli · UPnP renderers | Installs, configures & drives |
| **1 · OS / kernel** | RT scheduling · CPU pinning · ALSA | Tunes |

<!-- No "IRQs" in layer 1: the app does not move interrupts. BACKLOG: see
     audiogravity.ops/BACKLOG.md, "La box ne règle pas les interruptions". -->


It **installs and configures** the engines that run on the box (MPD, AirPlay, upmpdcli, Roon Bridge or Roon Server, HQPlayer Embedded or its NAA), **drives** the ones that run elsewhere (a Roon Core, HQPlayer on another computer, network renderers), **connects** your content sources, and **tunes** the OS kernel underneath — without replacing or hiding any of them.

## Requirements

- **Host** — a Linux server running **Debian 13 (Trixie) or later** — DietPi and Raspberry Pi OS included, in their Trixie release — on **x86_64** or **aarch64** (Raspberry Pi)
- **Audio output** — any ALSA-visible device: USB DAC, HAT, HDMI, S/PDIF…
- **Network** — a local network; any browser (phone, tablet, laptop) reaches the UI
- **Optional** — a public HTTPS **domain** for passkeys (WebAuthn) and Web Push
- **Streaming** — an active subscription only for the services you use (Qobuz, Tidal, HIGHRESAUDIO)

## Editions

| Edition | Price | What it unlocks |
|---------|-------|-----------------|
| **Trial** | Free · 30 days | Full access to every Pro feature |
| **Starter** | Free · forever | The music on the box and internet radio, with the player and Now Playing; outputs (the box's DAC or a network speaker); DSD protection; Profiles, Services, Audio Software, System, Users & passkeys, push notifications, Config (editor + guided setup) |
| **Pro** | €49 lifetime · 1 machine | Everything in Starter, plus Qobuz, Tidal & HIGHRESAUDIO, UPnP media servers, Roon, HQPlayer, listening history, Pipeline, Systemd, Performance |

Pro is a lifetime license — no subscription, no renewal. See [EDITIONS.md](EDITIONS.md) and [EULA.md](EULA.md). Licensing details in [License](#license) below.

## Quick install

```bash
# Recommended — all-in-one (core + ui on the same box)
curl -fsSL https://audiogravity.app/install.sh | sudo bash

# Advanced — core and ui separately (e.g. ui on a different host)
curl -fsSL https://audiogravity.app/install-core.sh | sudo bash
curl -fsSL https://audiogravity.app/install-ui.sh | sudo bash
```

> **One-click self-update** covers a **co-located** core + ui (the recommended all-in-one
> setup): one action updates the whole box. A **split install** (core and ui on different
> hosts) is not auto-updated end-to-end — update each side by re-running its installer.

### Options

The installers accept optional flags; the all-in-one `install.sh` takes them all.

Core (`install-core.sh`):

- **`--vapid-email`** — contact address for Web Push (the VAPID `sub`). If
  omitted, Audiogravi<sup>ty</sup>'s own push address is used.
- **`--public-url`** — the public URL your users open Audiogravi<sup>ty</sup> from. The
  installer derives the WebAuthn origin and Relying Party ID from it, enabling
  **passkeys** (Face ID / Touch ID / Windows Hello). Passkeys require a real
  HTTPS **domain** — they do **not** work over a bare IP address, which browsers
  reject. Omit this flag if you don't use passkeys.

Interface (`install-ui.sh`):

- **`--https`** — serves the interface over HTTPS, with the box's own certificate, on port 443 (what a new install chooses by default).
- **`--http`** — plain HTTP on port 8080, for a box behind a reverse proxy that handles HTTPS.
- **`--port`** — another port. See the manual's [Installation](docs/manual/02-installation.md) chapter for the ports allowed.

Both: **`--version`** installs a given release instead of the latest.

```bash
curl -fsSL https://audiogravity.app/install-core.sh | sudo bash -s -- \
    --vapid-email you@example.com \
    --public-url https://audiogravity.example.com
```

| Flag            | Sets                                         | Example                            |
|-----------------|----------------------------------------------|------------------------------------|
| `--vapid-email` | VAPID `sub` (push contact)                   | `you@example.com`                  |
| `--public-url`  | `WEBAUTHN_ORIGIN` + derived `WEBAUTHN_RP_ID` | `https://audiogravity.example.com` |

> Use the exact origin your browser shows (scheme + host + port).
> `--public-url https://ag.example.com:8443` → `WEBAUTHN_ORIGIN=https://ag.example.com:8443`
> and `WEBAUTHN_RP_ID=ag.example.com`. To share passkeys across sub-domains, set a
> parent `WEBAUTHN_RP_ID` (e.g. `example.com`) manually in
> `/opt/audiogravity/core/.env` and restart the core.

## Updating

- **One-click** — when a newer release is available, the Admin page shows an update banner. One action (with your admin password) downloads it, swaps the binary, health-checks the new version and **rolls back automatically** on failure — no terminal. On an all-in-one box, core and ui update together.
- **Manual** — re-run the installer(s) above; your configuration (`.env`) is preserved.

> One-click self-update covers a **co-located** core + ui (mono-host / all-in-one). A **split install** (core and ui on different hosts) is updated per-side — re-run each installer.

**Uninstall** — `sudo /opt/audiogravity/uninstall.sh` (core) · `sudo /var/www/audiogravity-ui/uninstall.sh` (ui).

## Install as PWA

On a self-signed setup, trust the box's certificate on the device first — an untrusted
certificate stops the app from installing. See the manual's
[First run → Trust the box's certificate](docs/manual/03-first-run.md#7-trust-the-boxs-certificate-once-per-device).

<details>
<summary><strong>iOS (Safari)</strong></summary>

1. Open **Safari** → navigate to your Audiogravi<sup>ty</sup> URL
2. Tap **Share** (square with arrow)
3. **Add to Home Screen** → **Add**
4. Open from home screen — runs fullscreen

> On iOS (16.4 or later) the installed app is also what receives push notifications: a Safari tab cannot.
</details>

<details>
<summary><strong>Android (Chrome)</strong></summary>

1. Open **Chrome** → navigate to your Audiogravi<sup>ty</sup> URL
2. Tap **⋮** menu → **Add to Home screen** or **Install app**
3. Tap **Install**
4. Open from home screen — runs fullscreen
</details>

## The Audiogravi<sup>ty</sup> ecosystem

<!-- One neutral wordmark, no light/dark pair: prefers-color-scheme follows the READER'S
     OPERATING SYSTEM, not their GitHub theme, so a black logo landed on GitHub's dark
     background whenever the two settings disagreed. #7d8590 clears 3:1 on both
     backgrounds (3.73 on white, 5.07 on #0d1117) and depends on no setting at all. -->
<p align="center">
  <img src="assets/pics/audiogravity.svg" width="320" alt="Audiogravity wordmark" />
</p>

Three components, three official logos:

<table>
  <tr>
    <td align="center" width="33%"><img src="assets/pics/audiogravity-app.png" width="180" alt="Audiogravity app logo" /></td>
    <td align="center" width="33%"><img src="assets/pics/audiogravity-lic.png" width="180" alt="Audiogravity admin server logo" /></td>
    <td align="center" width="33%"><img src="assets/pics/audiogravity-web.png" width="180" alt="Audiogravity site logo" /></td>
  </tr>
  <tr>
    <td align="center"><strong>Audiogravi<sup>ty</sup> app</strong><br/>The streamer control app — <a href="https://github.com/audiogravity/audiogravity.ui">ui</a> (MIT) + core (proprietary)</td>
    <td align="center"><strong>Audiogravi<sup>ty</sup> admin server</strong><br/>Licence activation, download portal &amp; fleet update signal</td>
    <td align="center"><strong>Audiogravi<sup>ty</sup> site</strong><br/>This landing page &amp; release distribution</td>
  </tr>
</table>

## Test report

| Suite | Tests | Status |
|-------|------:|--------|
| Core | 7936 | ✅ |
| UI | 4848 | ✅ |
| **Total** | **12784** | ✅ |

Last run: 2026-11-29 17:14 UTC

See [TEST_REPORT.md](TEST_REPORT.md) for the UI tests, one by one.

## Documentation

- **[User Manual](docs/manual/)** — the complete guide: install, first-run setup, listening, streaming, outputs, administration, updating, troubleshooting
- **[Guides](docs/guides/)** — answers to the questions audiophiles ask about Raspberry Pi and Linux streamers — DACs, libraries, streaming, Roon, HQPlayer, DSD — checked and dated
- **[Blog](docs/blog/)** — hi-fi equipment, what it takes to use it with a streamer today, and news of Audiogravi<sup>ty</sup>
- **Press release** — Audiogravi<sup>ty</sup> 1.1, in [English](press/Audiogravity-1.1-press-release.pdf) and [French](press/Audiogravity-1.1-communique-de-presse.pdf), each with its fact sheet; the four screenshots full size in [a ZIP](press/audiogravity-1.1-screenshots.zip)
- **1.0's press release** — in [English](press/Audiogravity-1.0-press-release.pdf) and [French](press/Audiogravity-1.0-communique-de-presse.pdf), each with its fact sheet; the nine screenshots full size in [a ZIP](press/audiogravity-1.0-screenshots.zip); all three presented on [the blog](docs/blog/audiogravity-1-0-press-release.md)
- [RELEASE_NOTES.md](RELEASE_NOTES.md) — synthesized release notes per version
- [CHANGELOG.md](CHANGELOG.md) — detailed changelog (single source of truth)
- [EDITIONS.md](EDITIONS.md) · [EULA.md](EULA.md) — editions and end-user licence agreement
- [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) — open-source components and license attributions
- [FAQ →](https://audiogravity.app/#faq) — frequently asked questions

## Support

- **Questions, ideas, your setup** — [GitHub Discussions](https://github.com/audiogravity/audiogravity.site/discussions), the owners' community
- **Bug reports** — [open an issue](https://github.com/audiogravity/audiogravity.site/issues)
- **Contact** — [contact@audiogravity.app](mailto:contact@audiogravity.app)
- **Website** — [audiogravity.app](https://audiogravity.app)

## Roadmap

Audiogravi<sup>ty</sup> **1.0** is out — open to everyone, no invitation and no token. On the horizon: a ready-to-flash system image, Diretta alongside the HQPlayer NAA already supported, and multiroom.

## Contributing

The interface — [audiogravity.ui](https://github.com/audiogravity/audiogravity.ui) — is **MIT-licensed**: read it, fork it, build on it. Pull requests are not accepted at this stage; to report a bug, [open an issue](https://github.com/audiogravity/audiogravity.site/issues) here, and to suggest a feature, post it in [Discussions → Ideas](https://github.com/audiogravity/audiogravity.site/discussions/categories/ideas). The core engine is proprietary (shipped as a compiled binary).

## License

Audiogravi<sup>ty</sup> uses a **dual-license** model:

- **Interface** ([audiogravity.ui](https://github.com/audiogravity/audiogravity.ui)) — [MIT](https://github.com/audiogravity/audiogravity.ui/blob/main/LICENSE). Open source — fork it or build on it.
- **Core engine** — Proprietary. Distributed as a compiled binary under the [EULA](EULA.md).

Audiogravi<sup>ty</sup> also incorporates open-source components — see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

> [Roon](https://roon.app), [HQPlayer](https://www.signalyst.com), AirPlay, [Qobuz](https://www.qobuz.com), [Tidal](https://tidal.com) and [HIGHRESAUDIO](https://www.highresaudio.com), and their respective logos, are trademarks of their respective owners. Audiogravi<sup>ty</sup> is not affiliated with, endorsed by, or sponsored by any of them: it interoperates with their software as a client, and each remains the property of its owner.
