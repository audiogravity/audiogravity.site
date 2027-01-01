# 5. Library & streaming

Browse everything from one interface: your local files, your UPnP/DLNA media servers,
and the streaming services — Qobuz, Tidal and HIGHRESAUDIO — side by side. Search
results are directly playable, with titles and cover art. Pick a track, pick an
output, and the music flows at full resolution.

## How the Library tab is organised

The Library tab holds several views, one per tab of its bar:

- **Browse** — albums for the source you selected, with infinite scroll.
- **Search** — full-text across artists, albums and tracks. Tapping an **artist**
  opens that artist's albums — across your local library and, with Pro, Qobuz, Tidal
  and HIGHRESAUDIO — with a back control to return to your results. In your local
  library, an artist with no album of their own — a guest on a few tracks — opens the
  albums they play on, under *Albums with…*.
- **Queue** — what's playing and coming up.
- **Sources** — pick the source to listen to (local, streaming, Roon, UPnP server): it
  moves to the top, under **Selected source**, and says **Playing** or **Paused** while it
  plays. On Starter, those that come with Pro carry a padlock. A streaming service you have
  not signed in to says **Sign in**: tap it to sign in (see [Manage](#manage) below). Signing
  in or out of a service updates this list straight away. Outputs never appear here: a
  network speaker and HQPlayer are destinations, not places to browse. At the bottom,
  **Received by the box** holds what other devices send to the box (see
  [below](#received-by-the-box)).
- **Outputs** — where the audio goes: the box's outputs, HQPlayer and the network
  speakers, or Roon's zones when Roon is the source (see
  [6. Outputs & engines](06-outputs-engines.md#the-output-selector)).
- **Radio** — internet radio, with tabs of its own (see [Internet radio](#internet-radio)
  below).
- **Stats** — what the box has played: time listened and when, sources, sound quality,
  most played (see [Listening history](#listening-history) below).

<img src="images/ios-sources.webp" alt="The Sources view: the line Qobuz to Heed Abacus, playing, in FLAC 24-bit / 96 kHz; Qobuz selected and playing; the other sources; the UPnP server the box knows; and, received by the box, AirPlay and the UPnP Bridge, both off" width="360" height="828">

### What plays, and where

**Sources** and **Outputs** both open on a line that says what you are listening to and
where it goes — *Qobuz → Heed Abacus* —, with **HQPlayer** between the two when it
processes the music. Under it: **Playing** or **Paused**, then the format of the track.

When nothing plays, the line names the source you selected and the output, greyed, with
**Stopped**. It says **Unreachable** when the output does not answer.

Tap the line to open the full-screen player.

### Received by the box

At the bottom of **Sources**, **AirPlay** and the **UPnP Bridge** are the music other
devices send to the box: an iPhone playing to it over AirPlay, an app that casts to it.
Each says **Playing** or **Paused** while a device sends it music — a tap then opens the
full-screen player —, **On** while it waits for one, and **Off** while it is switched off:
tap it to open the **Services** tab on it, where **START** switches it on.

## Manage

**Manage**, at the right end of the bar in **Sources** and in **Outputs**, holds what you
set once and seldom touch again — so that **Sources** and **Outputs** only ask you what to
listen to, and where. From top to bottom:

- **Streaming accounts** — signing in to Qobuz, Tidal and HIGHRESAUDIO, and out of them (see
  [Streaming services](#streaming-services) below).
- **UPnP servers** — the media servers the box knows, and the search for new ones (see
  [UPnP / DLNA media servers](#upnp--dlna-media-servers) below).
- **HQPlayer** — which HQPlayer the box uses (see
  [6. Outputs & engines](06-outputs-engines.md#hqplayer)).
- **Network speakers** — the UPnP renderers, Google Cast and AirPlay speakers the box
  knows, and the search for new ones (see
  [6. Outputs & engines](06-outputs-engines.md#google-cast-speakers)).

The arrow at its top left takes you back to the tab you opened it from. On Starter, the
streaming accounts, the media servers and HQPlayer carry a padlock here too.

<img src="images/ios-manage.webp" alt="Manage: the streaming accounts — Qobuz, Tidal and HIGHRESAUDIO, each signed in, with Disconnect — then the UPnP server the box knows, and the address field and Scan button that look for more" width="360" height="710">

## Your local library

Files on your NAS or USB drive (served by MPD) appear as a browsable, searchable
source — album view with infinite scroll, full-text search, queue management. You can
also **cast local files to a network renderer**, just like a streaming service (see
[6. Outputs & engines](06-outputs-engines.md)).

### When you add music

Copy the new albums into your music folder, then, in the Library:

1. Press **Refresh** — at the right end of the bar, or beside the **Albums** title.
2. The icon turns while the box reads your music folder again; the albums already listed
   stay on screen. A large library takes longer.
3. The list comes back with the new albums, and the message **Library refreshed** says the
   reading is over. **Library up to date** instead means the music folder has not changed
   since it was last read: if your new albums are not in the list, check that they were
   copied into your music folder.

If the box cannot reach your music — the NAS is switched off or off the network — it
leaves your library as it is and says so: switch the NAS on, then press **Refresh** again.

## UPnP / DLNA media servers

Media servers come with **Pro**.
**Sources** lists the media servers the box knows, under **UPnP servers**: tap one to browse
it. To add one — **MinimServer**, for instance:

1. Open **Manage**. Under **UPnP servers**, tap **Scan**.
2. The servers the scan finds are listed above the button, and the box remembers them —
   even one that is off the next time you scan.

A scan only finds servers on the same network as the box. For one on another network
segment or another VLAN, type its address in the field beside **Scan** before tapping it —
for MinimServer, its full device address, which the note under the field spells out. If a
server still does not appear, see
[9. Troubleshooting](09-troubleshooting.md#a-upnp-renderer-or-media-server-isnt-discovered).

When a server you open does not answer, the screen says so within a few seconds: switch
the server on, then open it again. If its address has changed, **Scan** again — with the
new address typed in the field first, for a server on another network.

In **Manage**, a **left-swipe** on a server removes it, once you confirm.

Browse any server's tree, with each entry's titles and cover art:

- An **album** or a **playlist** of the server carries **Play** and **+** at the end of its
  row: **Play** plays it whole, **+** adds it whole to the queue. Tap the row itself to
  open it.
- Inside an album or a playlist, **tap a track** — or its **Play** — to play the album
  from that track on. The tracks before it are not queued. Its **+** adds that track
  alone.
- Anywhere else — in a folder, for instance — a track plays on its own. A folder only
  opens.
- A long list goes on as you scroll down. Past 1,000 entries, **Show more** at its foot
  lists the next ones.

<img src="images/ios-media-server.webp" alt="A media server's albums: MinimServer's 474 albums, each row with its cover, title and artist, and the Play and + buttons that play or queue it whole" width="360" height="470">

An album or a playlist of more than 5,000 tracks does not play, whole or from one of its
tracks: the message says how many it holds. A track's **+** still adds it alone.

## Roon

Roon comes with **Pro**.
Pick Roon in **Sources**, then the zone to play in under **Outputs**. The Library then shows
the albums of your Roon library, and **Search** looks for its artists, albums and tracks: an
artist it finds opens their albums.

- **Tap an album** to play it: it takes the place of what the zone had in its queue. Its
  **+** adds it at the end of that queue.
- **Roon**, at the top right of the albums, opens Roon's own browser: your library as Roon
  sorts it, your playlists, your live radio and your genres. A long list goes on as you
  scroll down. Past 1,000 entries, **Show more** at its foot lists the next ones.
- When Roon cannot do what you ask, a message gives the reason. *Roon has closed this list:
  open it again* means that the list on screen is out of date — Roon has restarted, for
  instance. The browser then goes back to its start; for the albums, press **Refresh**,
  beside the **Albums** title.

## Streaming services

The streaming services come with **Pro** — once the trial is over, without a licence,
their tracks left in the queue no longer play, and **Queue** shows them with a padlock.
All three deliver audio at its native resolution. Each requires **your own active
subscription** — Audiogravi<sup>ty</sup> provides no access itself.

Sign in to them in **Manage**, under **Streaming accounts** — or tap a service that says
**Sign in** in **Sources**, which opens its card there. The session is then kept alive and
refreshed for you. Each card says **Signed in** once you are, with **Disconnect**.

### Qobuz

Tap **Sign in** — an **OAuth2** login opens; sign in there and Qobuz redirects back
automatically, and the card says **Signed in**. Hi-Res up to 24-bit / 192 kHz,
plus full search.

#### Browsing Qobuz

The bar carries these shelves — **Favorites**, **Purchases**, **Shelves**,
**Playlists**, **Genres** — and each one opens a strip of its own underneath.

**Shelves** holds Qobuz's own selections: **New Releases**, **All New Releases**,
**Selection**, **Qobuzissims**, **Press Awards**, **Best Sellers**, **Most Streamed**,
**Ideal Discography** and **Harmonia Mundi**.

**Purchases** is what you have **bought** from Qobuz, as opposed to what you stream —
their counterpart to the HIGHRESAUDIO vault. A bought album plays like any other, to
your local output, to a network renderer or through HQPlayer, and it stays yours
whether or not a subscription is running.

**Playlists** opens a second strip with two ways in: **Editorial**, the selections
Qobuz publishes, and **Mine**, the playlists on your account — the ones you made and
the ones you follow. A playlist behaves like an album — tap it to play it, or send the
whole thing to the queue with its **+** — and says *Playlist* on its card. Its **open**
button, at the bottom left of the cover, shows what it holds: see *A playlist's page*
below. You can also add tracks and albums to the playlists you made, and create new
ones, from the box: see *Adding to your playlists*.

The editorial collection is large, so two more strips sort it the way Qobuz does. The
first holds Qobuz's own categories — **Hi-Res**, **New Releases**, **Focus**, **Moods**,
**Artists** and more — with **All** at the front, where it opens. The second holds the
main genres, with **All genres** at the front. The two combine: pick **Hi-Res**, then
**Jazz**, for the Hi-Res jazz selections — the heading above them says *Hi-Res · Jazz*.
Each selection shows the wide picture Qobuz made for it; your own playlists keep a
square cover.

**Genres** is Qobuz's second way of arranging the same catalogue. Pick a genre and the
strip becomes that genre plus its own subdivisions, with **All** standing for the whole
genre, and the heading above the albums says where you are.

> **Qobuz search takes words, not filters.** Type what you are looking for; there is no
> form to narrow a Qobuz search by genre, format or release type.

### Tidal

Tidal uses the **PKCE** flow: tap **Sign in**, sign in on Tidal's page, and Tidal lands on a fixed
redirect page (`tidal.com/android/login/auth?code=…`) that a web app can't intercept —
so **copy that full URL** from the address bar and paste it back into the Tidal card:
the sign-in completes on its own. In Chrome or Edge on a computer, on the box's `https`
address, you don't even paste: come back to the app and the card picks the copied URL
up — allow clipboard access when the browser asks. If the Tidal page doesn't open, the
card offers a link to it; if you closed it or the card asks you to reopen it, tap
**Reopen Tidal page**. You only do this once. Lossless FLAC (HiFi / HiFi Plus), with
in-track seek.

#### Browsing Tidal

The bar carries these shelves — **Favorites**, **Shelves**, **Playlists**, **Genres**,
**Moods**, **Explore** — each opening a strip of its own.

**Shelves** is Tidal's own list, so a shelf they add appears without an update to
Audiogravi<sup>ty</sup>.

**Playlists** gathers Tidal's three surfaces on one strip: the selections their
editors publish, the playlists on your account, and the **charts** — *TIDAL's Top
Hits* and the per-genre hit lists beside it.

**Genres** are one level deep — Tidal publishes no sub-genres — so this strip does not
drill the way Qobuz's and HIGHRESAUDIO's do.

**Moods** holds playlists and never albums, which is how Tidal files them.

**Explore** opens Tidal's own navigation: **HiRes**, the **decades**, the **record
labels** and their full genre pages. A page there holds either further pages, which the
strip drills in place the way the genres do, or sections of content, which open on a
strip of their own.

Unlike Qobuz and HIGHRESAUDIO, Tidal has no **Purchases** shelf.

### HIGHRESAUDIO

Simpler still — enter your account **email and password** directly in the card and tap
**Sign in**: no redirect, no copy-paste. FLAC at each album's own resolution, as HIGHRESAUDIO sends it. Your
password is stored encrypted on the device.

> **One device per HRA account.** HIGHRESAUDIO allows a single active device — connecting
> Audiogravi<sup>ty</sup> signs you out of your other HRA players.

#### Browsing HIGHRESAUDIO

The bar carries these shelves — **Favorites**, **Vault**, **Categories**, **Charts**,
**Playlists**, **Labels**, **Genres** — and each one opens a strip of its own
underneath.

**Categories** holds the shop categories HIGHRESAUDIO publishes. The list comes from
them, so a category they add appears without an update to Audiogravi<sup>ty</sup>.

**Charts** is the ranking their own front page shows.

**Labels** is the imprints HIGHRESAUDIO names — *2L* and *audite* among them. Several
serve the same albums as the matching *… Highlights* category.

**Vault** is what you have **bought** from HIGHRESAUDIO, as opposed to what you stream.
The albums play in full without being downloaded, like any other — to your local
output, to a network renderer, through HQPlayer — and they stay yours whether or not a
subscription is running.

That last point has a consequence worth knowing: an account that only ever bought
albums, with no subscription at all, signs in perfectly well and is offered the Vault
**alone** — the shop, the favourites, the genres and the playlists all need a
subscription. Its card in **Manage** says as much next to the account name.

**Genres** is HIGHRESAUDIO's second way of arranging the same catalogue. Pick a genre
and the strip becomes that genre plus its own subdivisions, with **All** standing for
the whole genre. The heading above the albums says where you are — *Soundtrack ·
Original Score*.

**Playlists** opens the same second strip with four ways in: **Editorial**, the
selections HIGHRESAUDIO publishes, **Mine**, the playlists belonging to your account,
and **Genre** and **Theme**, the two ways HIGHRESAUDIO files those same editorial
selections. A playlist behaves like an album — tap it to play it, or send the whole
thing to the queue with its **+** — and says *Playlist* on its card, so a selection is
never mistaken for a record. Its **open** button, at the bottom left of the cover, shows
what it holds: see *A playlist's page* below. You can also add tracks and albums to
your own playlists, and create new ones, from the box: see *Adding to your playlists*.

The editorial collection is large, so a third strip sorts it onto HIGHRESAUDIO's own
shelves — **New Releases**, **Recommended**, **Popular** and **Moods** — with **All**
at the front, where it opens. Keep **All** in mind: some of the older selections are
filed under no shelf at all, and it is the only view that holds them.

#### Narrowing a HIGHRESAUDIO search

Under the search box, **Advanced search** unfolds the form HIGHRESAUDIO's own
application offers, criterion for criterion: **Artist**, **Composer**, **Label**,
**Year**, **Format**, **Mood**, and the **order** results come back in. The eighth
criterion is the search box itself — the words you type — so there is one text field,
not two.

A criterion is a search on its own: you can leave the box empty, ask for the label
*ECM* and press **Search**. The form is applied by that button rather than as you
type, because a filtered search is the one slow thing HIGHRESAUDIO does — the first
time a given search is asked it can take the better part of a minute, and a second or
two every time after. If it takes too long the screen says so and invites you to ask
again, which usually answers at once.

Three things behave the way HIGHRESAUDIO's catalogue behaves, and are worth knowing
before they surprise you. **Year** is the year an album was put *online*, not the year
it was recorded: *Innuendo* is a 1991 record and answers to 2026. Choosing a
**format** makes their catalogue ignore the words typed — ask for *queen* in FLAC 192
and you get the same albums as for any other word — which is what their own
application does too. And a **mood** currently changes nothing: the same albums come
back with it and without it.

An **order** arranges an answer, it does not produce one: choosing one on its own
returns nothing, and the form says so rather than searching.

### Favorites — star an album from the app

On Qobuz, Tidal and HIGHRESAUDIO albums, a **star** — on the album card in the browse
grid and on search results — adds the album to (or removes it from) **your favorites
on that service**, with one tap. The star is filled when the album is already a
favorite, updates instantly, and stays in sync between browsing and search.

<img src="images/ios-browse.webp" alt="The streaming browse grid: category pills, album covers, the favorite star, add-to-playlist and add-to-queue" width="360" height="424">

### Adding to your playlists

The track you are listening to, or a whole album, can go into one of the playlists of
your Qobuz or HIGHRESAUDIO account.

- **The track playing now** — open the full-screen player: on a Qobuz or HIGHRESAUDIO
  track, the button beside the title (three lines and a **+**) adds it.
- **An album** — the same button sits next to the star on Qobuz and HIGHRESAUDIO album
  covers, and on album rows in the search results.

Then:

1. A window lists your playlists. Tap the one you want.
2. Or tap **New playlist**, type a name, and tap **Create and add**: the playlist is
   created in your account with the track or the album in it.
3. A message says what happened: added, or *Already in this playlist* — nothing is
   ever added twice. For an album, it says how many tracks went in and how many were
   already there.

On Qobuz, the window lists the playlists you made: one you follow belongs to someone
else, and only its owner can add to it.

The button is not offered on your HIGHRESAUDIO purchases (**Vault**). On a playlist it
is not on the cover, but on each of its tracks, from the playlist's page.

### A playlist's page

Every Qobuz and HIGHRESAUDIO playlist — yours, and the selections the service
publishes — has a page of its own. Tapping a playlist still plays it; to see what it
holds, tap its **open** button (a list with a note), at the bottom left of the cover or
at the end of its row.

The page shows the playlist's name, its description, how many tracks it holds and how
long it lasts, then the tracks themselves:

- **Play** plays the whole playlist; **Queue** adds it to the queue.
- **Tap a track** to play the playlist from that track on. The tracks before it are not
  queued.
- The back button at the top returns to the playlists, where you left them.

On **your own playlists**:

- The button at the end of a track's row (a list with a **−**) **removes** the track
  from the playlist, at once.
- The **pencil** renames the playlist; its description can be changed at the same time.
- The **bin** deletes the playlist from your account, once you confirm. Its tracks stay
  in the catalogue; only the playlist goes.

On **a selection** the service publishes — and on Qobuz, on **a playlist you follow** —
each track carries the **Add to playlist** button instead, to copy it into one of your
own playlists.

### Creating an empty playlist

In **Playlists › Mine**, on Qobuz or HIGHRESAUDIO, the first tile is **New playlist**:

1. Tap it.
2. Give the playlist a name, and a description if you like.
3. Tap **Create**.

The playlist starts empty. Fill it with the **Add to playlist** button, from the player
or from an album.

On Qobuz, a playlist created from the box — here or from the **Add to playlist**
window — is **private**: it does not show on your public Qobuz profile. To make it
public, use a Qobuz app.


### Subscriptions at a glance

| Service | For Hi-Res you need | Without it |
|---------|---------------------|------------|
| Qobuz | Qobuz **Studio** or **Sublime** | you stay signed in; every track plays as a **30-second excerpt** |
| Tidal | Tidal **HiFi** or **HiFi Plus** | the same — 30 seconds per track, whatever quality is set |
| HIGHRESAUDIO | an active **HIGHRESAUDIO** subscription | the catalogue is refused; your **Vault** still plays in full |

### When a subscription ends

None of the three locks you out, and that is the confusing part: the service keeps
signing you in, the catalogue keeps browsing, and pressing play still produces sound.
Qobuz and Tidal simply serve a **thirty-second excerpt** of each track — at any quality
setting, so nothing about the setting explains it. Audiogravi<sup>ty</sup> cannot tell
that from a very short song either.

So its card in **Manage** says it, under the account name: **`No subscription · 30-second
previews`** for Qobuz and Tidal, **`purchases only, no subscription`** for
HIGHRESAUDIO. It is read again from the service from time to time rather than
remembered from the day you signed in — the line is still right the day the plan
lapses.

## Internet radio

Internet radio is a **first-class source** — stations flow through the same transport
as your FLAC library, route to the same output, and show the same hi-fi readout. The
radio view has three sub-tabs:

- **My Live Radio** — your own collection (custom stations + saved hits). The default
  tab; it hosts the **Add custom station** form. A brand-new box arrives with a few
  starter stations (FIP, Classic Vinyl HD…) already here — keep them or remove them.
  An upgrade never touches your collection.
- **Favorites** — your starred stations.
- **Search** — a query box with **country** and **genre** filters and a **Lossless
  only** box, backed by the Radio Browser catalogue. Ticked, the box keeps only the
  stations that stream without loss, in FLAC; the first such search can take a few
  seconds, while the box checks the stations the catalogue cannot vouch for. A checked
  station's row shows its format as its stream gives it: *FLAC* and its resolution,
  such as *24bit / 48kHz*.

On each station card: **tap** to play, the **star** toggles Favorites, and the **+**
adds the station to My Live Radio. **⋯** unfolds what else the station allows, under
it: **Edit station** on a saved station (in My Live Radio or Favorites), and **Remove
from My Live Radio** on one already there. Outside Search, a **left-swipe** removes the
station from the current list. Both ask you to confirm first. If the station is one you
added by hand and no other list keeps it, the question warns that its address will be
lost — and in that case only, the star asks too.

<img src="images/ios-radio.webp" alt="My Live Radio: the three sub-tabs, the Add custom station button, and station rows with their logo, country, bitrate, codec badge and favourite star" width="360" height="369">

### Where the stations come from, and what is sent back

Search results come from [Radio Browser](https://www.radio-browser.info), a free,
community-run catalogue that Audiogravi<sup>ty</sup> does not operate. When it is
unavailable — which does happen — search stops working until it is back. Your own
stations are unaffected: **My Live Radio** and **Favorites** are stored on your box and
keep playing regardless, and a search you have already run keeps showing its last
results while the catalogue is unreachable, for up to a day.

That catalogue ranks stations by how often they are played, and Audiogravi<sup>ty</sup>
sorts your search results by that ranking. In return it asks the software using it to
report each play, so when you start a station its identifier is sent to Radio Browser —
and nothing else: no account, no listening history, no information about you or your
box. Stations you added by hand are never reported, and neither is a station that failed
to start.

If you would rather nothing left your box at all, set `RADIO_REPORT_PLAYS=false` in
`/opt/audiogravity/core/.env` and restart the core
(`sudo systemctl restart ag-core-server`). Search and playback are unchanged by this;
only the report stops.

## Listening history

The **Stats** tab shows what the box has played: how long you listened, on which days
and at what times of the week, through which sources and outputs, in what sound quality
and which genres, your most played artists, albums and tracks, and your latest listens.
The figures come with **Pro**; on Starter, the tab shows them behind a padlock.

1. Open **Library**, then **Stats**.
2. Pick a period at the top: **7 days**, **30 days**, **12 months** or **All**. Every
   figure below follows it.
3. **Listening time** has one bar per day — per month for 12 months and All. Tap a bar
   to read its time above the chart.
4. **When you listen** maps your week: a row per day, Monday to Sunday, and a square
   per hour. A square's colour says how much the box played at that hour, on average per
   week over the period, from **Less** to **More** as the legend under the grid shows.
   Tap a square to read its time above the grid.
5. **By source**, **By output**, **Sound quality** and **Genres** show where that time
   went. In **Sound quality**, AirPlay counts in the quality the iPhone, iPad or Mac
   sends, and **Unknown** is the time whose format the box could not read. Genres follow
   one list whatever the service: an album Qobuz files under *Soul/Funk/R&B* and a track
   Tidal files under *R&B/Soul* both count as **Soul & R&B**, and your own files and radio
   stations are read against the same list. In **Genres**, **Unknown** gathers what names
   no genre: AirPlay and some streams carry none, and a radio station counts there when
   its description names no genre of the list.
6. Under **Most played**, switch between **Artists**, **Albums** and **Tracks**. Each row
   shows its cover; an artist shows the cover of the album of theirs you play most.
   **Recently played** lists your latest listens, whatever the period, a station with its
   logo. Older listens may show a music note until you play the same track or album again.

<img src="images/ios-stats.webp" alt="The Stats view over 30 days: the time listened with its listens, albums and days with music, a bar per day, and the week's hours, Saturday 21:00 tapped" width="360" height="763">

What counts as a listen:

- a track counts once it has played for **30 seconds**; pauses are not counted;
- a listen counts in the hours it actually played: one started at 20:50 for half an
  hour fills 20:00 and 21:00 in **When you listen**, and a pause fills no square;
- a radio station counts as **one listen** for as long as you stayed on it, whatever
  songs it announced;
- what is playing counts too: once it has played 30 seconds, it comes first in
  **Recently played**, marked **IN PROGRESS** with the time it has played so far, and
  every figure includes it. While **Stats** is on screen, it keeps up with what plays;
  a track on pause keeps its time, without the mark;
- what plays through **Roon** or **HQPlayer** is not counted.

### Turning the history off, or clearing it

The box keeps the history on every edition, and on every edition you can stop it. At the
bottom of **Stats**:

- the **Keep a history of what plays** switch turns recording off — the listen in
  progress is dropped too — and back on. While it is off, a line at the top of **Stats**
  says so; its **Go to the switch** button takes you to it;
- **Clear history…** erases everything recorded, once you confirm. This cannot be
  undone.

A guest account can do neither. The history stays on your box: nothing of it is sent
anywhere.
