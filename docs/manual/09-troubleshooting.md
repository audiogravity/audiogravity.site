# 9. Troubleshooting

Most issues come down to a service that isn't running, an output that points at the
wrong device, or a network hop that's flaky. Audiogravi<sup>ty</sup> surfaces all three in the
interface.

**Before you write in**, open **System › Actions › Support Report**. It gathers the state
of the whole box in one gesture — versions, services, outputs, configuration files,
library — with passwords and tokens removed, and gives you a **Copy** button. Paste it
into your message. See [7. Administration](07-administration.md#support-report).

## No sound / wrong output

**Read the message first.** Audiogravi<sup>ty</sup> tells you why a track will not play,
as a notification and under the output in the fullscreen player. Start there — the
answer is usually on screen:

- *"Output in use by another player"* — your sound card is **exclusive** (that is what
  makes bit-perfect playback possible), so only one player can hold it at a time.
  Stop the other one — often HQPlayer: turn its **Use as output** switch off and the
  card is released (see [6. Outputs & engines](06-outputs-engines.md)).
  From version 1.1.0, the [support report](07-administration.md#support-report) names the
  program that has the card.
- *"… is using the DAC"* — you turned HQPlayer Embedded back on as the output, or gave it
  another output, while another program holds that DAC; the message names it. Stop that
  program in **Services**, then try again.
- *"Output unavailable"* — the box's player could not use its output. Check that your DAC is
  switched on and plugged in, then play again. **Before version 1.1.0**, a box with several
  outputs could also start again with none of them on: pick yours again in the
  [output selector](06-outputs-engines.md#the-output-selector).
- *"Track could not be reached"* — the box could not get the track from where it comes
  from: an internet radio that is off the air, a box that has lost its internet
  connection, or — for Qobuz, Tidal and HIGHRESAUDIO, whose tracks come through
  Audiogravi<sup>ty</sup> — Audiogravi<sup>ty</sup> not running at that moment, just after a
  restart or an update. Check that the box is online, then play the track again.
- *"Track could not be read"* — the track was reached but could not be played: the radio
  or the service refused it, or the file is damaged. Try another track; if every track
  of a streaming service fails, see
  [Streaming fails or a track won't play](#streaming-fails-or-a-track-wont-play).
- *"HQPlayer Embedded runs on this box and holds its DAC"* — the box is on the Starter
  Edition, and HQPlayer comes with Pro: the HQPlayer Embedded running on the box keeps the
  DAC to itself. Stop it from **Services** to play on the DAC, or activate a licence (see
  [7. Administration → Licence](07-administration.md#licence)).
- *"its network audio daemon (NAA) is not running"* — HQPlayer is your output but the
  piece that feeds your DAC is stopped. Start it in **Services**, or turn the switch
  off to play locally.
- *"which HQPlayer cannot decode"* — the track is in one of the few formats
  Audiogravi<sup>ty</sup> does not convert for HQPlayer: a DST-compressed DFF, Speex or
  AMR; the message names it. (The full list is in
  [6. Outputs & engines](06-outputs-engines.md#what-can-and-cannot-go-through-hqplayer).)
  Turn the switch off to play it on the local output. A whole album is refused if
  **any** of its tracks is in such a format — the message names that track — so you get
  one clear answer instead of music stopping partway through.
- *"HQPlayer could not open this track"* (or *"could not open 2 of 12 tracks"*) —
  HQPlayer accepted the track, then dropped it without an error of its own: a file it
  cannot reach, or cannot decode. The message names the tracks; for a long list, it comes once
  the whole of it is sent, minutes after the music started. If HQPlayer kept part of the
  list, the rest plays; if it kept nothing, nothing is sent to play. When many are missing,
  the network or the internet connection was down while the list was being sent: play it
  again. When it is every MP3, or every radio station, a firewall may stand between HQPlayer
  and the box's port **8010**
  ([6. Outputs & engines](06-outputs-engines.md#what-can-and-cannot-go-through-hqplayer)).
  Otherwise, turn **Use as output** off to play them on the local output.
- *"40 of 60 tracks were not added to HQPlayer's queue"* — the end of a long list was not
  sent: HQPlayer stopped answering for a minute, or its playlist was changed from its own
  remote meanwhile; the message says which. What HQPlayer has already received goes on
  playing. Play the list again to have it whole.
- *"this box runs NAA 6, which does not work with HQPlayer 5.x"* — the adapter on your box
  and the HQPlayer it feeds are on different major lines, and that pair carries no audio.
  Open **Audio Software** and install the NAA line the message names: the version offered
  there follows your HQPlayer. Or turn **Use as output** off to play on the local DAC.
- *"Both HQPlayer and a network renderer are selected"* — pick one.
- *"The speaker you selected is not answering"* — the renderer is asleep, off the
  network, or still reconnecting. Wake it up, or pick another output. Audiogravi<sup>ty</sup>
  refuses rather than playing out of the local DAC behind your back.
- *"says it is playing but its position is not moving"* — HQPlayer accepted the track
  and reports playing, but nothing is coming out: the sound card is held elsewhere.
  Same fix as the first entry.
- *"accepted the track but never started playing it"* — either the sound card is busy,
  or HQPlayer cannot decode that format.
- *"HQPlayer was restarted while your music was starting"* — HQPlayer Embedded was restarted
  from **Services**, or stopped by itself, before the first note, and lost what you had sent
  it. Play it again. If the same track does it each time, turn **Use as output** off to play
  it on the local output.

> **A message can arrive a few seconds after you press play.** Whether sound really
> came out of HQPlayer cannot be known instantly — a heavy chain takes time to start.
> Playback begins immediately and the check runs behind it, so a problem shows up
> under the output shortly after, not at the moment of the tap. It clears on its own
> as soon as the music plays.

<img src="images/ios-output-busy.webp" alt="The fullscreen player showing, under the output, the reason playback will not start: the output is in use by another player" width="360" height="780">

If nothing is displayed:

- Check the **output selector** (**Library → Outputs**) — is the right destination (Local
  DAC vs a network renderer) selected?
- In **Services**, confirm the relevant service (mpd, shairport-sync…) is **RUNNING**.
- **Then open the support report rather than hunting.** Its *Audio stack* section
  prints, for each service, the output chosen for it in **Guided** next to the one that
  service's own configuration names, and marks the line when the two lead to different
  sound cards. A flagged line means the service plays elsewhere than chosen: after a
  switch from the signal path, a configuration edited by hand, or — on a box set up
  before version 1.0.1 — an output still written as a card number that now leads to
  another card. If that is not what you want, choose its output again in
  **Guided → output**: its configuration is rewritten.

## My DAC is not in the output list (Raspberry Pi HAT)

A **HAT** — a DAC board stacked on the Pi's GPIO header (HiFiBerry, IQaudIO, Allo,
Pi-DAC…) — is not plug-and-play the way a USB DAC is. Linux creates a sound card for it
only once `/boot/firmware/config.txt` names its **device-tree overlay**. Until then the
board is invisible to the entire system, and no setting in Audiogravi<sup>ty</sup> can reveal
it: the output list mirrors the sound cards Linux exposes, nothing more. This is a
one-time manual step, and it is the same on every Pi-based music player.

> **Why is it not automatic?** The HAT standard lets a board carry a small memory chip
> describing itself, which the Pi's firmware reads at boot and acts on with no
> configuration at all. Many audio HATs ship that chip blank, so there is nothing to
> read — and the board's own chips sit on a bus that stays powered off until an overlay
> declares it. Nothing can be probed before the declaration exists.

**1. Confirm the board really is missing.** Over SSH, or in the browser **Terminal**
(System tab, admin):

```bash
cat /proc/asound/cards
```

If your DAC is not in that list, this section applies. If it *is* listed, the problem
lies elsewhere — go back to [No sound / wrong output](#no-sound--wrong-output).

**2. Find the overlay name for your board.** Every Raspberry Pi OS image ships the full
catalogue — around forty audio boards — and your kernel version, because some vendors
changed their overlay names at kernel **6.1.77**:

```bash
grep -iE "^Name:.*(hifiberry|iqaudio|allo|dac|digi|audio)" /boot/firmware/overlays/README
uname -r
```

Cross-check the name against your manufacturer's own documentation. HiFiBerry, for
instance, publishes one line per board and splits it by kernel version: a **DAC+ Pro /
DAC2 Pro** takes `hifiberry-dacplus` below 6.1.77 and `hifiberry-dacplus-pro` at or
above it — the wrong one still produces sound, but drives the clock from the Pi instead
of the board's own oscillators, which is precisely what you paid the Pro version for.

**3. Declare the board, then reboot.**

```bash
# Back the file up first — a broken boot file leaves the box unreachable
sudo cp /boot/firmware/config.txt /boot/firmware/config.txt.bak-$(date +%F)
sudo nano /boot/firmware/config.txt
```

Make three changes at the **top** of the file, before the first `[…]` line — settings
placed after one apply only to that model of Pi:

| Change | Line | Effect |
|---|---|---|
| Required | `dtoverlay=hifiberry-dacplus-pro` *(your board's line)* | Declares the DAC |
| Recommended | `dtparam=audio=on` → `dtparam=audio=off` | Turns the Pi's own headphone jack off |
| Optional | `dtoverlay=vc4-kms-v3d` → `dtoverlay=vc4-kms-v3d,noaudio` | Turns HDMI audio off |

The last two are not cosmetic: with the jack and both HDMI outputs still active, your
DAC is one candidate among four and Audiogravi<sup>ty</sup> will not presume which one you
meant. Silence them and it selects your DAC on its own. Skip them only if you actually
use the jack or HDMI sound.

Then reboot:

```bash
sudo reboot
```

**4. Verify, then point Audiogravi<sup>ty</sup> at it.**

```bash
aplay -l
```

Your DAC should now be listed — under its real name, `HiFiBerry DAC+ Pro` and the like,
not a generic label. Back in the interface, run **Guided → output** (see
[3. First run](03-first-run.md)) and pick it: that is the step that writes the output
into each service's configuration. Detection alone routes nothing.

> **If nothing appears after the reboot**, the board is declared but not answering.
> Check that it is fully seated on the header, and — a documented quirk on some
> installs — try adding `force_eeprom_read=0` to the same file.
>
> **If the box does not come back on the network**, the boot file is at fault. Power it
> off, read the SD card on another computer, and rename your `config.txt.bak-…` back to
> `config.txt`. This is why step 3 starts with a backup.

> **On an older image**, this file lives at `/boot/config.txt` instead. Recent Raspberry
> Pi OS releases leave a stub there pointing to the new location — if you open it and it
> says the file has moved, follow it.

## The signal path is empty

The Pipeline tab shows what is playing, and then nothing underneath — no box, no
converter, no speakers.

The view draws a device only when audio actually flows through one of the connections
**you have described**, and a new box carries an example chain: a converter reached over
USB and optical. Two common cases leave that example unmatched, and the panel names which
one you are in:

- **It names an output it found** — “this box is playing through *HiFiBerry DAC+ Pro*,
  which your described chain does not mention”. Your hardware is fine and the music plays;
  the description is simply not yours yet. A **HAT board** mounted on a Raspberry Pi's
  connector is the usual case, since the example declares USB and optical. Describe your
  own chain in **Pipeline → CONFIG** on a computer and the path appears.
- **It says nothing is flowing** — the description matches your gear, but no music is on
  its way through it. Start playing, and the path lights up.

**CONFIG** sits at the top of the Pipeline tab, on a phone as on a computer. The
description is a text file, so writing one from scratch is far easier at a keyboard.

The description is yours to maintain: Audiogravi<sup>ty</sup> never changes the chain you
describe. See
[6. Outputs & engines → The signal path](06-outputs-engines.md#the-signal-path-and-the-chain-you-describe).

## A service won't start

- Open **Services** → click the service name for its detail modal (live metrics and its
  recent actions), then **restart** it.
- If a **Systemd** tuning override made it unstable, use **Restore Backup** (its previous
  settings) or **Remove Override** (its original settings) on the Systemd tab (Pro) — a
  running service is restarted on them.
- For deeper output, use the browser **Terminal** (System tab, admin) — e.g.
  `systemctl status mpd` / `journalctl -u mpd -e`.

## Disk or network stays empty for a service

Its **DISK** or **NET** figure shows a dash and draws no graph, while CPU moves.

Those two are counted per service, and the counting is off until you ask for it. Open the
**Systemd** tab, pick the service, and enable **IO Accounting** and **IP Accounting** in
its override editor. The figures appear within seconds — no reboot, and no effect on
playback. The Systemd tab comes with Pro: switched on during the trial, the counting stays on
once it ends.

A dash is not a zero: a service that genuinely reads nothing from disk shows `0`, not a
dash.

## Memory shows a dash for every service

In **Services**, every card shows a dash (—) where the memory figure should be, and draws
no memory graph, while the CPU figures next to them move normally.

Nothing is wrong with the services: your box's **kernel was started with memory accounting
switched off**, so there is no figure for anyone to read. A Raspberry Pi starts that way on
its own. systemd itself reports nothing for those services, and Audiogravi<sup>ty</sup> can
only show what the system measures. CPU keeps working because that counter is enabled and
the memory one is not.

**Confirm it in two commands**, over SSH or in the browser **Terminal** (System tab, admin):

```bash
cat /sys/fs/cgroup/cgroup.controllers   # 'memory' missing from the list
cat /proc/cmdline                       # contains cgroup_disable=memory
```

**Turn the counter on** by adding one word at the end of the boot command line:

```bash
# Back the file up first — a broken boot file leaves the box unreachable
sudo cp /boot/firmware/cmdline.txt /boot/firmware/cmdline.txt.bak-$(date +%F)
sudo sed -i '1 s/$/ cgroup_enable=memory/' /boot/firmware/cmdline.txt
cat /boot/firmware/cmdline.txt
```

The last command shows the file: check that it is still a single line, now ending with
`cgroup_enable=memory`. Only then restart:

```bash
sudo reboot
```

Once the box is back, the figures appear on their own, and
`cat /sys/fs/cgroup/cgroup.controllers` now lists `memory`. Don't look for
`cgroup_disable=memory` in that file: the Pi adds it by itself, and the word you added at
the end takes over.

> **This file is a single line.** Every setting sits on it, separated by spaces — an
> editor that adds a line break makes the box fail to boot. If you edit it by hand instead,
> change only the words you came for, save, and check the file still holds one line
> (`wc -l` answers 0 or 1).
>
> **If the box does not come back**, power it off, read the SD card on another computer,
> and rename your `cmdline.txt.bak-…` back to `cmdline.txt`. This is why the first command
> above is a backup.

To switch the counter off again, remove `cgroup_enable=memory` from the end of the line and
restart.

> **On an older image** this file lives at `/boot/cmdline.txt` instead.

## An MPD app on my phone or computer can't reach the box

Nothing you do through Audiogravi<sup>ty</sup> is affected — the interface, casting to
the box and playback itself all keep working. What stops working is a third-party MPD
app connecting to the box directly, because that door is closed on purpose.

Control the box from the Audiogravi<sup>ty</sup> interface, or cast to it as a UPnP
renderer, which stays open on the network. If a third-party MPD app is part of how you
listen, tell us through [Getting help](#getting-help).

## New music doesn't appear in the library

The box reads your music folder when you ask it to: after copying albums into it, press
**Refresh** in the Library (see
[5. Library & streaming → When you add music](05-library-streaming.md#when-you-add-music)).
The new albums appear once the icon stops turning.

- **"Library not refreshed — The music folder is empty or out of reach"**: the box cannot
  see your music — the NAS is switched off, asleep or off the network. Your library is left
  as it is. Switch the NAS on, check it is reachable, then press **Refresh** again.
- **Still missing after a Refresh**: check the albums were copied into the folder your
  library uses — the one picked as **Music library** in the **Config** tab (see
  [3. First run → Change output or library later](03-first-run.md#5-change-output-or-library-later-guided-mode)).

## Streaming fails or a track won't play

- **Streaming tracks no longer play, while the music on the box does.** The box is on
  the Starter Edition — the trial, or a time-limited licence, has ended — and the
  streaming services come with Pro. Their tracks left in the queue are skipped, and
  Library → Queue shows them with a padlock: when nothing else is left, Play says *Only
  streaming tracks are left in the queue*, and a queue that also holds music from the box
  plays that music and says *Streaming services are part of the Pro edition*. Library →
  Sources shows the three services with a padlock; they play again once a licence is
  activated (see [7. Administration → Licence](07-administration.md#licence)).
- **A track is skipped as playback starts** — *Some tracks were skipped: HIGHRESAUDIO
  could not provide “…”: the next track plays.* The service did not send that track,
  which happens even with a subscription. The next track plays and the skipped one stays
  in the queue. When none of the tracks could be had, playback does not start and a
  message says so. If that happens with every track, open **Manage**, at the top right of
  **Library → Sources**: the service may need you to sign in again, or be out of reach.
- Confirm the service is **Signed in** in **Manage**, and **read the line under
  the account name** — it states what the service will actually play, which is not the
  quality Audiogravi<sup>ty</sup> asks for (see
  [5. Library & streaming](05-library-streaming.md#when-a-subscription-ends)).
- A track that played before but fails later: **retry it**.
- **Every track stops after thirty seconds.** The subscription has ended. Qobuz and
  Tidal keep the account signed in and keep serving music — thirty seconds of each
  track, at any quality setting. Its card in **Manage** says so under the account name:
  *No subscription · 30-second previews*. Nothing on the box is at fault, and no
  setting changes it.
- **HIGHRESAUDIO** allows a single active device — if it signed out, reconnect.
- **Tidal plays nothing, while everything else does.** Set Tidal's quality to a lossless
  one. Its lower quality settings (HIGH, LOW) produce no sound at all on any output —
  not quieter or worse, nothing. A particular album can do the same if Tidal does not
  publish it in lossless; try another release. With HQPlayer as your output you get a
  message saying so; on your DAC you get only the silence, which is why this is the
  entry to check first.
- **With HQPlayer as your output**, a track in a format HQPlayer cannot decode is
  converted to FLAC on the way out, wherever it comes from — your library, a media server
  or a radio station. Only a DST-compressed DFF, Speex and AMR are refused, and the
  message names the format and the track. Turn **Use as output** off to play it on the
  local output. The *source* makes no difference: every source reaches HQPlayer,
  streaming services included — the formats it accepts, and those it does not, are
  listed in
  [6. Outputs & engines](06-outputs-engines.md#what-can-and-cannot-go-through-hqplayer).

## After an update, the app shows an old version and says the core is offline

The version line under the logo names a release you no longer run, and the status beside
it reads **CORE · OFFLINE** — while the box itself is up and answers from another browser.

The app is installed on your device, and a copy of it is stored there so it opens
instantly and keeps working when the network blinks. That copy normally replaces itself:
the app checks for a newer one every few minutes and reloads once it has it. A device
that was asleep, offline, or closed during the update can miss that exchange and keep
serving you the copy it already had. The old copy asks the box for things the new
version moved, gets nothing back, and reports what it honestly sees — no answer, so
**offline**. It is your app that is stale, not your box that is down.

**Reload the page bypassing the stored copy.** On a desktop browser, hold **Shift** (or
**⌘**) while clicking reload. In the installed app, where there is no reload button,
close it completely — every window — and open it again; if it still shows the old
version, open the same address in a normal browser tab, which has the button, and the
installed app picks up the new copy on its next start.

As a last resort, clear the site's stored data for the box's address in your browser's
settings. Nothing of yours lives there: your accounts, licence and audio configuration
are all on the box.

## The page does not open — "refused to connect"

The browser says *This site can't be reached* and *refused to connect* — in Safari, *can't
connect to the server*; in Firefox, *Unable to connect*. Something answers at that address,
but not the interface: the address now belongs to another device, the port or the
`http`/`https` part is not the right one, or the interface is stopped.

If the page waits instead, then gives up — *took too long to respond* — nothing answers at
that address at all. Check that the box is on and connected, then find its address as below.

**1. Ask the box.** On the box itself — in a terminal, with a keyboard and a screen plugged
in, or over SSH from a computer — type these three commands:

```bash
ip route get 1.1.1.1
pgrep -a avahi
pgrep -af audiogravity-ui
```

- The first shows the box's **address** on your network: the number after `src`.
- The second shows its **name**, between square brackets: `[musics.local]`.
- The last shows how the interface is served: its port is the number right after
  `--port` — not the one after `--ca-port`, nor the `8000` of `--core` — and `--ssl`
  means HTTPS.

**2. Open the address that matches the last line.**

- `--port 443` and `--ssl` → `https://<name>.local`
- `--port 8080`, without `--ssl` → `http://<name>.local:8080`
- another port — `--port 9000`, say — and `--ssl` → `https://<name>.local:9000`; without
  `--ssl` → `http://<name>.local:9000`
- nothing → the interface is stopped: step 3

If the name does not open, put the address after `src` in its place. In HTTPS, the
browser may warn about the certificate first: see
[The browser warns about the certificate](#the-browser-warns-about-the-certificate-or-the-app-wont-install).

**3. If the interface is stopped, start it again**, then reload the page:

```bash
sudo systemctl restart ag-ui-server
```

If it still does not open, this command shows why — include what it shows when you write in
(see [Getting help](#getting-help)):

```bash
sudo systemctl status ag-ui-server
```

When the answer is that `ag-ui-server.service` is not found, the interface is not installed
on this box: install it, see [2. Installation](02-installation.md).

**To serve it on its usual port again**, or to switch between HTTP and HTTPS, run the
interface's installer again with `--https` (port 443) or `--http` (port 8080) — see
[2. Installation → Optional flags (ui installer)](02-installation.md#optional-flags-ui-installer).
A bookmark or a home-screen icon made on the old address then has to be made again: see the
next entry.

## A bookmark, or the home-screen icon, opens on nothing

Almost always, the router has given the box a new address, and your bookmark or icon
still points at the old one. An installed app is the worst case: it has no address bar
to correct and shows no error — it just opens on a blank page.

Every box also answers to **its own name**, `https://<name>.local`, where `<name>` is
the first part of its hostname — a box called `musics` answers to `musics.local`, and
so does one called `musics.1` ([find your box's name](02-installation.md#find-your-boxs-name)).
That name follows the box when its address changes.
**Add the app from the name rather than from the address** and the problem does not
come back.

- **The interface changed mode or port** — it was installed again in HTTP rather than
  HTTPS, or the reverse, or on another port. The icon keeps opening the old address:
  remove it, then add the app again from the new one. A bookmark, the same way.
- **Two devices with the same name** — when another device on the network already
  answers to that name, the box takes the next free one, `musics-2.local`, and the
  interface's installer says so in yellow. Which of the two keeps the plain name can
  change when they restart, so a `-2` name is no address to keep. Give the box a hostname
  of its own — on Debian, `sudo hostnamectl set-hostname <new-name>`, with the same new
  name on the `127.0.1.1` line of `/etc/hosts` — restart it, then run the interface's
  installer again: it prints the new name, and its certificate carries it.
- **The name doesn't answer** — names are announced over multicast (mDNS), so the
  device asking must be on the **same subnet**: another VLAN needs an mDNS repeater on
  the router, and some access points filter multicast. On the same network it resolves
  with nothing to install on iOS, macOS and Windows, and on most Android versions.
- **You still need the address** — your router's client list has it, and the installer
  printed it at the end of the install. On the box itself, `ip route get 1.1.1.1` shows
  it, after `src` (see
  [The page does not open](#the-page-does-not-open--refused-to-connect)).

## The browser warns about the certificate, or the app won't install

On a self-signed setup the box signs its own certificate, so no browser knows it
until you say so.

- **On an iPhone or iPad, the address does not open at all** — Safari offers no way past
  the warning, so there is nothing to accept and no way in until the box's authority is
  trusted. This is the one case where the step is not optional:
  [3. First run → Trust the box's certificate](03-first-run.md#7-trust-the-boxs-certificate-once-per-device).
- **A warning on every visit (Android, computer)** — accept it to look around; to stop
  the warnings and unlock the app install, trust the box's authority once per device,
  same step.
- **iPhone or iPad: still a warning after installing the profile** — installed is not
  trusted. **Settings → General → About → Certificate Trust Settings**, turn on
  **Audiogravity Local CA** — step 5 of
  [3. First run → 7](03-first-run.md#7-trust-the-boxs-certificate-once-per-device).
- **Android: no *Install* bar, and no *Install and create shortcut* in Chrome's menu** —
  both need a trusted certificate. Same fix. There is nothing wrong with the site itself.
- **iPhone or iPad: the icon opens in Safari, with an address bar** — it was added with
  **Open as Web App** off. Remove the icon and add it again, with that switch on:
  [3. First run → 8](03-first-run.md#8-install-it-as-an-app-recommended-on-phones).
- **The home-screen icon opens on an error** — the app window has no way to show the
  "accept the risk" page a browser tab does, so an untrusted certificate simply fails
  there. Trust the authority, then reopen the app.
- **You upgraded, and the warning changed** — older boxes carried a certificate no
  modern browser accepts, whatever you did with it. Upgrading replaces it and creates
  the authority; trust that once and the app installs. Nothing to undo first, and any
  copy of the old certificate you had installed on a phone can simply be removed.
- **You changed the box's address, or its name** — the certificate is reissued
  automatically to carry both, and the authority does not change, so devices that
  already trust it need nothing.

## A control snaps back, or an action says it failed

Audiogravi<sup>ty</sup> reads the player's answer before showing a command as done, so a
control that returns to its previous state is reporting a **refusal** — it is not a missed
tap, and repeating it will not help until the cause is fixed.

- **The volume slider glides back.** The output has no volume control Audiogravi<sup>ty</sup>
  can drive. Use the DAC's own control, or your amplifier's.
- **Play/pause flips back, or next/previous does nothing.** The player refused or could
  not be reached; check it is running under Services, and see *No sound / wrong output*
  above.
- **Adding to the queue, or removing from it, reports an error.** The message carries the
  player's own reason. The usual ones: the track or album has left the library index since
  the page was drawn (press **Refresh** in the Library), a radio station whose address the player
  rejects, or a queue row already removed from another device — reopen the queue to see
  its real content.
- **Queueing an album added only some of its tracks.** The count you are shown is what
  actually went in. Queue the rest again, and if it repeats, press **Refresh** in the
  Library.

## The progress bar won't move

Jumping inside a track is declined — and says so — in two cases, neither of them a fault:

- **The first seconds of a Tidal track's first listen.** The track plays while it is still
  arriving; the seekable copy is ready a few seconds in. Wait a moment and drag again — the
  rest of that first listen seeks normally. With HQPlayer as your output, from version 1.1.0,
  the bar cannot be dragged until then.
- **Two jumps in quick succession.** The second is declined while the first is still
  being applied. Wait a moment and drag again.

An internet radio station shows **Live** instead of a progress bar: a live broadcast has
no end to jump to.

## A listen is missing from Stats

- **It played for less than 30 seconds.** Shorter plays are not counted — what is
  playing shows once it has played 30 seconds.
- **Recording is off.** **Library → Stats** then says so at the top: tap **Go to the
  switch** and turn **Keep a history of what plays** back on.
- **It played through Roon or HQPlayer.** Those are not counted.

See [5. Library & streaming → Listening history](05-library-streaming.md#listening-history).

## Casting to a renderer stalls

- Check the renderer is reachable on the LAN and appears in the output selector.
- Network renderers depend on your local network — run the
  [Network test](07-administration.md#network-test) (Performance tab, Pro) to check
  jitter/loss.

<img src="images/ios-network-test.webp" alt="The network stability test after a ping run: an EXCELLENT verdict with min, average, max latency, jitter and packet loss" width="360" height="702">

## A UPnP renderer or media server isn't discovered

UPnP discovery rides on **multicast** (SSDP). If a device you know is on doesn't
show up after a scan in the Library's **Manage**:

- Make sure the box and the device are on the **same subnet / VLAN** — multicast
  rarely crosses network segments.
- On managed switches or mesh Wi-Fi, look for **IGMP snooping** settings — snooping
  without an IGMP querier silently eats multicast; either enable the querier or
  disable snooping for that LAN.
- Some Wi-Fi access points ship with **multicast filtering / "IGMP proxy"** enabled —
  try the device on Ethernet to isolate the cause.
- A **media server** on another subnet can still be added: type its address in the field
  beside **Scan** (see [5. Library & streaming](05-library-streaming.md#upnp--dlna-media-servers)).

## A Google Cast or AirPlay speaker isn't found, or refuses to play

The box plays to these speakers from version 1.1.0.

**The scan finds nothing** — *No Cast speaker found on the network*, or *No AirPlay speaker
found on the network*. These speakers announce themselves over **mDNS/Bonjour** (UDP 5353
multicast):

- Look for the speaker from your phone first — in the Google Home app, or in the AirPlay list
  of an iPhone. If the phone doesn't see it either, look at the speaker: is it on, and on your
  network?
- The speaker must be on the **same subnet** as the box — mDNS does not cross VLANs without an
  mDNS repeater on the router. Your phone may be on another network than the box: it can then
  see a speaker that the box does not.
- The same **multicast filtering** culprits as above (IGMP snooping, AP isolation,
  "client/guest isolation" on the Wi-Fi network) also hide these speakers.

**The search itself fails** — the line under the button starts with *The search failed*. The
speakers have nothing to do with it:

- ***avahi, which the box searches with, does not answer*** — this program has been turned off
  on the box. Turn it back on, then scan again:

  ```bash
  sudo systemctl unmask avahi-daemon.service avahi-daemon.socket
  sudo systemctl enable --now avahi-daemon
  ```

- ***the box does not answer*** — your phone has lost the box. See whether the app's other
  pages load, then scan again.

**The speaker is found, but refuses to play** — the app gives the reason:

- **It asks for a code or a password** — tap the speaker and give it: see
  [6. Outputs & engines → AirPlay speakers](06-outputs-engines.md#airplay-speakers). If it
  refuses one it used to accept, **Pair** or **Password** appears on it, to give it again.
- **Another device is playing on it** — stop the music there, then press play again.
- **It does not answer** — it is off, asleep or away from the network. Wake it up, or pick
  another output.
- **The list holds only DSD** — DSD is never sent to a Cast or AirPlay speaker. Play it on
  your DAC, or on a UPnP renderer that takes DSD.
- **It says *not supported*** — one of the first Apple TVs, which the box cannot play to.

## The box doesn't appear as an AirPlay speaker

AirPlay is announced over **mDNS/Bonjour** (UDP 5353 multicast):

- Confirm the **shairport-sync** service is RUNNING (Services tab).
- The sender (iPhone/Mac) must be on the **same subnet** — mDNS does not cross
  VLANs without an mDNS repeater on the router.
- The same **multicast filtering** culprits as above (IGMP snooping, AP isolation,
  "client/guest isolation" on the Wi-Fi network) also hide AirPlay devices.

## Audio glitches / dropouts

These checks use the Performance and Systemd tabs, which come with Pro — the trial opens them.

- Watch for a **THROTTLED** badge on a CPU core (Performance tab) — sustained
  throttling causes glitches. Improve cooling or ease the CPU governor; on a Raspberry
  Pi, a badge on every core points at the power supply: use one that can deliver the
  current the board needs.
- In the **RT process monitor**, audio processes should show **SCHED_FIFO / SCHED_RR**
  (green), not **NON-RT** (red) or **OUTRANKED** (orange). On the Systemd tab, open the
  program with *Edit Properties*, click *Audio Optimized*, then *Save Changes*.
- Run the [Latency test](07-administration.md#latency-test) — a high max latency points
  at scheduling contention.

## Manual NAS mount (terminal)

The library picker's **Add network share** covers CIFS/SMB. If you prefer the
terminal, or need **NFS**, mount the share yourself under `/mnt`: it is then offered as a
library source. Replace the address, the share and the account below with your NAS's own:
that is why these blocks come without a copy button.

**1. For CIFS / SMB, store the account** in a file only root can read: create it empty, then
write two lines in it.

```bash
sudo install -m 600 /dev/null /root/.smbcredentials
sudo nano /root/.smbcredentials
```

```text nocopy
username=nasuser
password=naspass
```

**2. Add one line to `/etc/fstab`** (`sudo nano /etc/fstab`) — CIFS/SMB *or* NFS, not both.

For **CIFS / SMB**:

```text nocopy
//192.168.1.20/music  /mnt/music  cifs  credentials=/root/.smbcredentials,ro,nofail,x-systemd.automount  0  0
```

For **NFS**, install its mount tool first, with `sudo apt-get install nfs-common`:

```text nocopy
192.168.1.20:/volume1/music  /mnt/music  nfs  ro,nofail,x-systemd.automount  0  0
```

The share is mounted read-only, when its folder is first opened: a NAS that is off when the
box starts delays nothing. Leave the SMB version out, and the box and the NAS agree on the
newest one both speak. Only a NAS too old for SMB 2.1 needs `vers=2.0` added to the line, or
`vers=1.0` as a last resort: SMB1 is insecure.

**3. Start it and check:**

```bash
sudo systemctl daemon-reload
sudo systemctl start mnt-music.automount
ls /mnt/music
```

The second command is named after the folder: `/mnt/music` gives `mnt-music`. Your music's
folders should be listed. If `ls` answers `No such device`, the share could not be mounted, and
`sudo systemctl status mnt-music.mount` shows why: `mount error(13): Permission denied` for a
wrong username or password, `mount error(2): No such file or directory` for a share name the
NAS does not know. Back in the picker, hit refresh — the share appears as a library choice.

## Locked out — no admin can log in

**`admin` / `admin123` refused after installing again?** An install over an existing one
keeps its accounts: sign in with the password chosen then. The installer says so at the
end — *Accounts kept from the existing install*. The default account comes back only on a
box that has no account.

Accounts live in `/opt/audiogravity/core/users.json` on the box. If the admin
password is lost, connect over SSH, remove that file, and re-run the installer
(see [8. Updating → Manual update](08-updating.md#manual-update)): when no user file exists, the
install seeds the default **`admin` / `admin123`** account again. This resets **all**
accounts and their passkeys — your audio configuration is untouched. Sign in, set a
fresh password immediately, and re-create the other accounts.

## HQPlayer Embedded stops after half an hour

The music stops, and the HQPlayer card shows it as unavailable although the service is
still running. Nothing is broken: **without a licence, Signalyst lets HQPlayer Embedded
run for 30 minutes at a time**, after which it stops taking commands until it is
restarted.

The half hour counts **from the moment HQPlayer Embedded starts**, not from the moment you
play something. If it had been running a while before you pressed play, you get the rest of
the half hour, not a fresh one.

To carry on:

1. Open **Services**, find **HQPlayer Embedded** and click **RESTART**.
2. **If your version is older than 1.1.0, lower its volume before you play**, on its card:
   HQPlayer starts at the volume of its own settings, -3 dB as installed, close to full
   volume — not at the one you had.
3. **Start your music again** — the restart leaves HQPlayer with an empty queue, and
   nothing resumes on its own.

Your output setting is kept, your volume too from version 1.1.0, and so is what you set under
**Configuration** on HQPlayer's own web page. What you chose with the card's **DSP** button is
not: HQPlayer is back on the filter, the noise shaper and the mode set there.

Or go on without it: turn **Use as output** off on its card, in **Library → Outputs**, and
start your music again. It goes straight to your DAC — see
[6. Outputs & engines → Playing without it](06-outputs-engines.md#hqplayer-embedded).

A licence from Signalyst removes the limit. It is bought from Signalyst directly, and
entered on HQPlayer Embedded's own web page — reachable from **Manage**, in the Library,
with **WEB UI** under **HQPlayer**. That page keeps answering while the half
hour is up, so you can go there without restarting anything first.

## Locked out of HQPlayer Embedded's web page

Audiogravi<sup>ty</sup> does not keep the password shown when HQPlayer Embedded was
installed, and HQPlayer's own page changes it only if you type the current one. If it is
lost, connect over SSH and set a new one with Signalyst's command:

```bash nocopy
sudo hqplayerd -s hqplayer <new password>
```

Then restart HQPlayer Embedded from the **Services** tab: it reads its password only when it
starts. HQPlayer's settings are untouched.

## HQPlayer Embedded: the DAC hisses instead of playing

Your DAC is receiving a DSD rate it cannot convert. It does not refuse it: it hisses, and
keeps hissing after the music stops, until it receives a rate it converts.

1. On HQPlayer Embedded's web page, open **Configuration** and, under **SDM settings**, set
   **Rate limit** to the highest DSD rate your DAC converts: see
   [6. Outputs & engines → HQPlayer Embedded](06-outputs-engines.md#hqplayer-embedded).
2. In the same section, set **Bit rate** to **Auto**; on its main page, set **Samplerate**
   to **Auto** as well — or both to a rate your DAC converts.
3. Play something: as soon as the DAC receives a rate it converts, the hiss stops.

## Passkeys or push notifications unavailable

**Push notifications** need the app opened over HTTPS, with the box's certificate trusted
on the device ([3. First run → Trust the box's certificate](03-first-run.md#7-trust-the-boxs-certificate-once-per-device)),
and, on an iPhone or iPad, the app added to the Home Screen
([7. Administration → Push notifications](07-administration.md#push-notifications)).
Turning **Notifications** on says what is missing.

**Passkeys** (WebAuthn) need the box's **name**, never its address. On an iPhone or iPad, open
the app from `https://<name>.local`, from the box's network, with its certificate trusted on
the device.
The interface installer turns them on for that name when it runs on the box in HTTPS —
unless another device of the network already answers to it, which the installer says. They
work from that one address only: a domain of your own, a reverse proxy or an interface on
another machine needs `--public-url` with the address you open (see
[2. Installation → Optional flags](02-installation.md#optional-flags-core-installer)). From
another network, where the name does not open, a real domain is the way:
[2. Installation → A real domain](02-installation.md#a-real-domain--optional).

## Notifications never reach an iPhone, iPad or Mac

Update the box ([8. Updating](08-updating.md)). Up to version 0.9.78, the box signed its
notifications with a contact address Apple's notification service refuses, whatever
`--vapid-email` said; the update replaces it — with Audiogravi<sup>ty</sup>'s own, or with
yours if you pass `--vapid-email` to the installer — and the devices already subscribed stay
subscribed.

## Version-mismatch banner

The interface and core are on different versions — update the other component. See
[8. Updating](08-updating.md).

## Audio Software: "the system's package manager was interrupted"

Installing, updating or removing a program in **Audio Software** is refused, with a
message that ends:

> *the system's package manager was interrupted during an earlier operation and refuses
> every change until it is repaired.*

An earlier installation stopped before the end — the box lost power, or restarted, while
it was running. The system keeps that installation on hold and accepts no other change
until it is finished. The rest of the box keeps working; only the program that was being
installed may not, until the last step below.

1. Open the browser **Terminal** (System tab, admin), or connect to the box over SSH.
2. Run:
   ```bash
   sudo dpkg --configure -a
   ```
3. In **Audio Software**, if the program that was being installed now shows as not
   installed, install it again first: that completes it. Then carry on with what you
   were doing.

## "Update failed to start — An update is already in progress"

A previous update was interrupted (power loss, reboot, or a crash mid-install) and
left a stale "in progress" marker, so the core refuses to start a new one.

- **No action needed in most cases** — the core treats a stuck update as dead after
  **15 minutes** and frees the lock automatically. Wait, then retry from the update
  banner.
- **To unblock immediately**, an admin can clear the marker from the Terminal and retry:
  ```bash
  sudo rm -f /etc/audiogravity/self-update.state
  ```
  This only resets the *status* flag; it does not touch the installed version. Check
  the current versions afterwards (App title / login screen) — if the core moved but
  the interface did not, re-run the interface installer (see [8. Updating](08-updating.md)).

## Changing the profiles between two versions

The services and profiles come with each version of Audiogravi<sup>ty</sup> (see
[7. Administration → Audio configuration](07-administration.md#audio-configuration-services--profiles)).
When one has to change before the next version — support may ask you to try one — a copy
of the file is changed by hand, then applied by a command that checks it first. Work on a
copy: the box reads the file itself as soon as it is saved, before any check.

1. Connect to the box over SSH.
2. Make a copy, and edit it:
   ```bash
   sudo cp /etc/audiogravity/audio-config.json /root/audio-config.json
   sudo nano /root/audio-config.json
   ```
3. Check it:
   ```bash
   sudo /opt/audiogravity/ag-apply-audio-config --check /root/audio-config.json
   ```
   A mistake is shown with where it is and why; nothing changes. Correct it and check again.
   The core checks it, so it must be running: if the command says it does not answer, start
   it with `sudo systemctl start ag-core-server`.
4. Apply it:
   ```bash
   sudo /opt/audiogravity/ag-apply-audio-config /root/audio-config.json
   ```
   The copy takes the file's place, the core restarts, and the command says how many
   profiles it now runs. Should the core not start on it, the command puts the previous
   file back.

The change lasts until the installer runs again — at the next update, or a reinstall —
which puts the shipped file back and keeps the one it replaces as
`/etc/audiogravity/audio-config.json.previous`.

## "License ended on …" in the licence panel

Your licence was issued to run until a date, and that date has passed. Nothing is broken
and nothing was tampered with: Audiogravi<sup>ty</sup> keeps running in **Starter Edition**,
your music and settings are untouched, and the Pro features come back the moment a current
licence is installed.

The panel keeps your **Order ID** on screen — you need it to renew. Use **License portal**
to download a `.lic` for an order you have already paid for, or **Upload new license** if
you have the file already.

> A licence that has ended is not the same as *"License file is invalid or bound to a
> different device"*. That message means the file does not match this installation — see
> the next section.

## Licence not recognised after a reinstall or a new machine

Reinstalling the operating system, or moving Audiogravi<sup>ty</sup> to another machine,
gives the box a new **Device ID**. Your licence belongs to the Device ID it was activated
on, so the new installation refuses it, with one of these messages:

- *"No license is tied to this box."* — when you tap **Restore license**;
- *"No license found for this key on this device."* — when you check your key;
- *"This license is bound to a different device."* — when you upload your old `.lic`
  file;
- *"License file is invalid or bound to a different device."* — in the licence panel,
  when the old file came back with a backup.

The licence portal cannot help here. Write to
[support@audiogravity.app](mailto:support@audiogravity.app) with your **Order ID** (in
your purchase email) and the new **Device ID**, shown in the licence panel with a copy
button: a licence reset is available on request. Once it is done, **Restore license** in the
licence panel brings Pro back on the new installation.

## Getting help

- **Questions, ideas, your setup** — ask the other owners in the
  [community discussions](https://github.com/audiogravity/audiogravity.site/discussions).
- **Bug reports** — [open an issue](https://github.com/audiogravity/audiogravity.site/issues).
- **Logs** — the System event log (in-app) and `journalctl -u ag-core-server` /
  `journalctl -u <service>` from the Terminal.
- More answers on the [website FAQ](https://audiogravity.app/#faq).
