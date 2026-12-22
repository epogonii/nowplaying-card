# Changelog

## 1.0.24

- Previous and next are hidden again while the player cannot use them, not
  greyed out (#27). On a full card their place stays empty, so play no longer
  slides off the middle of the row.
- Play also stays in the middle for a player that has repeat but no shuffle,
  such as Totem.

## 1.0.23

- A card for a player that could not go back or forward left that button
  out, and play slid off the middle of the row (#27). Both buttons now keep
  their place and are greyed out while the player cannot use them, on the
  card and in the panel alike.
- New switch on the Card page, Icon on the card: turns off the equalizer
  beside the title (#26). It is on by default, so the card looks as before.

## 1.0.22

- The preferences and the panel menu now come in Russian.

## 1.0.21

- On GNOME 45 and 46 the change in 1.0.20 that starts right-to-left titles
  at their right end threw an error the first time a title was too long for
  its space, and that title was then laid out late. It now works there as on
  newer versions.

## 1.0.20

- The preferences and the panel menu now come in Simplified Chinese (#22),
  with the wording checked by Zhou Yuqin. Other languages can be added the
  same way: see Translations in the README.
- A title in Hebrew, Arabic or another right-to-left script that is too long
  for its space showed its end first and scrolled the wrong way. It now
  starts at its right end and scrolls the other way.
- The copy button next to a wallet address on the About page did nothing. It
  now copies the address.

## 1.0.19

- In Quick Settings the card could land between the tiles of other
  extensions: tiles of an extension that started after it went below the
  card, and that order is not the same every time (#19). The card now stays
  at the bottom.
- On a track in Japanese, Thai, Arabic or another script that falls back to
  a taller font, the card and its cover grew taller, so they jumped in size
  from one track to the next (#20). The lines now keep one height, and the
  card one size.

## 1.0.18

- While the spectrum listened, the sound output could not go to sleep. With
  Follow all sound that is all the time, so Bluetooth headphones with
  multipoint would not switch to another device (#18). On PipeWire it now
  listens without keeping the output awake.
- With nothing playing, the ribbon now lies flat. It used to keep a thin wave
  (#18).

## 1.0.17

- Cover art a player links from the web, or sends inline, never showed on
  GNOME 49 and older: the card put the player's icon in its place (#17).

## 1.0.16

- New switch on the Panel page, Reverse direction: scrolling down over the
  button goes to the next track and up to the previous one (#16). It is off by
  default, so the wheel works as before.

## 1.0.15

- A notch of the wheel over the panel button counted twice: once as it came
  and once more in the form the shell makes up from it. It is one track or
  one volume step now.
- A quick turn of the wheel changes the volume by every notch in it (#14).
  Each notch started from the level the player had last confirmed, so a quick
  turn moved it by a single step.
- New setting on the Panel page, Volume step: how many percent one notch of
  the wheel changes the volume by, 1 to 25 (#14). The default, 5, is the step
  it had.
- A web app pinned from Firefox, with browser.taskbarTabs.enabled on, shows
  its own icon on the card and in the panel instead of Firefox's (#13). The
  card goes by the window that has the track in its title.

## 1.0.14

- VLC up to 3.0.21, which is what Ubuntu 24.04 ships, gets a card when it is
  started with a file or a playlist (#12). It says at start that it has
  nothing to play and never takes that back, so the card asks again when
  playback starts, pauses or stops.

## 1.0.13

- New setting on the Card page, Range: how many decibels under the loudest
  note the spectrum still shows, 12 to 48 (#12). Fewer make the columns and
  hills lower and livelier, which helps chiptunes and other dense sound that
  kept them near the top; more make them fuller. The bars on the card follow
  it too. The default, 32, draws everything as before.

## 1.0.12

- The spectrum has a new shape, Ribbon: the hills of Waves folded over a line
  through the middle and narrowed to a point at both ends, so they float in
  the panel instead of filling a box (#10). The low notes swell the middle and
  the high ones the sides, and it takes the spectrum's colours, a rainbow
  along it included, with the far hills fainter.
- New switch on the Card page, Rounded ends: solid and mirrored columns with
  round ends, and the peaks as dots. Segments are too short to round and the
  waves and the ribbon have no ends, so with those it is greyed out.
- A pause no longer snaps the icon to the same resting shape: the columns
  fall the way they do when the sound stops and stand where they land, and
  cycling colours stop where they are.
- Several players in the popup share one surface again: no tile each, a thin
  line between them instead. Only a folded row lights up under the pointer.

## 1.0.11

- A new icon: grey hills in fog in place of the violet tile.
- The spectrum has a new shape, Waves: the hills of the icon, in its greys,
  drifting by and rising with the sound. With Peak markers on, the peaks lift
  the far hill.
- On the About page the hills drift and rise slowly to a beat. They stand
  still when the desktop has animations off.
- New switch on the Card page, Follow all sound: the spectrum moves with any
  sound, calls and games included, even when nothing is playing, and falls flat
  on a pause instead of standing still (#6). It listens whenever the icon is on
  screen, so the sound card does not sleep, and before GNOME 50.2 the
  microphone indicator stays on.
- The moving icon costs the shell less: it steps on a timer of its own instead
  of the frame clock, which ran the shell through every frame of the screen. A
  new setting on the Card page, Frames a second, sets how often it moves, from
  10 to 60, 30 by default; fewer cost less.

## 1.0.10

- A wide picture, such as a video thumbnail, fills the square of the cover
  and is cut at the sides instead of being squeezed into it (#5).
- The equalizer on the card sits halfway between the title and the artist
  instead of at the top (#5).

## 1.0.9

- New switch on the Panel page, Player icon: the icon of the app that is
  playing, next to the equalizer, or in its place with Icon in the panel
  off (#3).
- Album art can be turned off on the Card page. The player's icon stands in
  for the picture, and nothing is fetched from the web.
- The equalizer bars can take the system accent colour, on GNOME 47 and
  later.
- Right click on the panel button can play or pause, or skip, instead of
  opening the menu. The menu still opens from the keyboard.
- The controls in the panel can be play and pause alone.
- The About page can put every setting back to its default, after asking.
- The About page starts with the icon and the name, centred, and its QR code
  keeps its size instead of filling the width of the page.
- A middle click on the panel button no longer acts twice on GNOME 45 to
  48, where play or pause undid itself and next skipped two tracks.

## 1.0.8

- The equalizer and the scrolling titles disconnect from the animations
  setting when they are destroyed, as the extensions.gnome.org review asked.
- Several players in the popup are separate tiles again. Only a lone card
  uses the popup as its background.

## 1.0.7

- The cover art has rounded corners. St does not clip a picture to the
  rounded tile it sits in, so a shader cuts the corners instead.
- A shell theme that is light while the system style is dark, or the other
  way round, no longer leaves the card with fills and dim text meant for
  the other background: the card and the panel button follow the colour of
  their own text (#2).
- The popup is a single surface instead of a card inside a menu, with the
  cover as tall as the text beside it, skip arrows and a slimmer pause
  spread over their row, and times that read 01:57 and −01:48 in a
  smaller size. The skip buttons in the panel get the same arrows.
- A track without an artist or a length keeps the empty row, so the card
  stays one size from song to song.
- Cover size changes the cover again: medium is as tall as the text, small
  and large are a quarter smaller and larger, and a larger cover widens the
  card instead of pushing the text out.
- The speaker in front of the volume slider mutes, and a second click
  brings the level back.
- A long title keeps its ellipsis when animations are turned off, and
  opening the popup no longer makes Clutter warn about stage views.

## 1.0.6

- Cover art that a player gives as a web address, the way Spotify does, is
  downloaded by the extension itself. The card no longer shows an empty
  square while it waits: the old cover, or the player's icon, stays until the
  new picture is here. A picture that does not load is asked for twice more
  before the card settles for the player's icon, and a wide picture from the
  web fills the square the way a local one does.
- The right-click menu marks the chosen item with a check mark instead of a
  dot.
- The spectrum helper starts with the `#!@GJS@ -m` line the
  extensions.gnome.org review asks of standalone GJS scripts.

## 1.0.5

- The spectrum helper removes its timeout, stdin watch and bus handlers
  before it exits, as the extensions.gnome.org review asked.

## 1.0.4

- New switch on the Panel page, Icon in the panel. Turn it off and the button
  shows only the track, handy next to another visualiser extension. The icon
  stays when there is no text.
- The panel button has a right-click menu: Always Show in Top Bar, Show When
  Active and Don't Show in Top Bar, and Settings to open the preferences. The
  Menu key and Shift+F10 open it too. Don't Show in Top Bar hides the button
  and the menu with it; the preferences bring it back. The same choice on the
  Panel page is called Visibility now and uses the same three names.
- A spectrum analyzer: columns that move with the sound itself, lowest notes
  on the left, instead of bars that only pretend. A switch in its own group on
  the Card page puts it in the top bar in place of the bars, and turning it off
  brings the bars back in the style they had. The same group picks the shape
  (segments, solid, or mirrored around the middle), the colours (the theme
  colour, red at the top, green to red, or a rainbow), eight to thirty-two
  columns, peak markers that hold for a moment, and the track next to the
  spectrum while it is on, whatever the Panel page says, with the spectrum
  kept beside it. The bars on the card follow the sound as well. A small
  helper listens to the default output through GStreamer's PulseAudio plugin,
  only while the icon is on screen and moving; without the plugin the icon
  goes back to pretending. Before GNOME 50.2 the microphone indicator shows
  while it listens.

## 1.0.3

- GNOME Shell 51 is back on the supported list, now that it is out. The card
  needed nothing for it: the quick settings menu's `open()` and `close()` take
  an options object there, and the card closes the menu with no arguments, and
  which of the two spellings of a box's axis to use has been read off the shell
  version since 48.
- The nested test stand runs on 51 as well. `Clutter.get_default_backend()` is
  gone there, so the probe's virtual pointer takes the backend off the stage's
  context when the old call is not around.

## 1.0.2

- The volume slider and the shuffle and repeat buttons start out hidden. Both
  only ever appear for players that carry them, and a card without them reads
  better on a fresh install; the preferences turn them back on.
- The card in its own popup is one em wider. A card showing the volume row and
  the loop buttons needed more width than 23em left it, and the few pixels it
  overran by put the equalizer in the top right corner on the card's rounded
  edge.

## 1.0.1

- The preferences come in three pages — Card, Panel and Players — rather than
  one long scroll, and two combo entries got shorter names so they fit.
- A track with no artist and no album leaves the second line out instead of
  repeating the player's name, which the icon beside the cover already says.
- The panel icon stays centred inside the plate drawn around it when a crowded
  top bar hands the button less room than it asked for.
- Disable leaves nothing behind: the equalizer and the card stack go down with
  the model, both animations drop their frame handler when they stop, and the
  card's geometry handlers go with the card.
- The extensions.gnome.org page carries a Donate button, from the donation
  links in `metadata.json`.
- GNOME 51 is off the supported list until it is out.

## 1.0

First release.

- Animated equalizer in the top bar, or an entry in Quick Settings.
- Media card with cover art, a seekable progress bar and transport controls
  for any MPRIS player.
- Several players stack up as an accordion; the row you open by hand stays
  open while that player is playing.
- Transport buttons in the panel, plus wheel and middle-click actions.
- Hides GNOME's own media section while running, and puts it back on disable.
- Equalizer bars with rounded ends, square ends, or rounded ends that cycle
  through colours while a player is playing.
- The bars follow the frame clock, so the step is even whatever the refresh
  rate is, and the timer only exists while something is playing.
- Three cards at once, up to ten by a setting; a player that starts playing
  takes one of the places.
- The cover grows to the height of the card and carries the application icon
  in its corner. Artwork covers that square whatever shape it arrived in, and
  is cropped rather than squeezed, whether the player points at a file, at a
  URL, or sends the picture inline; a track without any falls back to the
  player's own icon on a plain tile.
- Sizes that are not styles follow the display scale factor.
- Support links in the preferences: GitHub Sponsors and PayPal.
