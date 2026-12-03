<p align="center">
  <img src="icon-512.png" width="160" alt="Lightline logo">
</p>

<h1 align="center">Lightline</h1>

<p align="center">
  <b>Neon light-cycle battles in 3D. Cut rivals off with your light wall, online or in split screen.</b><br>
  Free in your browser on PC and phone. No download, no account.
</p>

<p align="center">
  <a href="https://daksh00178392.github.io/lightline/"><b>▶ Play now</b></a> ·
  <a href="https://lightline-arena.netlify.app/">Mirror (Netlify)</a> ·
  <a href="https://daksh00178392.github.io/lightline/media/lightline-trailer.mp4">Watch the trailer</a>
</p>

<p align="center"><i>Version 0.9 beta</i></p>

---

## Trailer

[![Lightline trailer. Click to watch](media/trailer-poster.jpg)](https://daksh00178392.github.io/lightline/media/lightline-trailer.mp4)

*Click the picture to watch the 36-second trailer. You can also [download it](media/lightline-trailer.mp4).*

## What is Lightline?

Every rider leaves a glowing wall of light behind them. Touch any wall and you crash. Steer, jump, boost and shunt to trap everyone else before they trap you.

<p>
  <img src="itch/page/screenshot-1-city.png" width="49%" alt="City Blocks at night">
  <img src="itch/page/screenshot-2-spires.png" width="49%" alt="Crystal Spires">
  <img src="itch/page/screenshot-4-stadium-daylight.png" width="49%" alt="Neon Stadium in daylight">
  <img src="itch/page/screenshot-5-canyon.png" width="49%" alt="Red Canyon">
</p>

## Ways to play

| Mode | Players | How it works |
|---|---|---|
| **Solo** | 1 | You against 3 bots, on easy, normal or hard. |
| **Split screen** | 2 on one screen | Keyboard, two controllers, or each player's phone used as a gamepad. |
| **Online** | Up to 4 | Quick match, a list of public rooms, or a private room with a 4-letter code or invite link. Bots fill empty places. |

### Match rules

- **Kill points:** +1 when a rider crashes into your wall, −1 when you crash into anything else. You respawn after 3 seconds. Matches last 3 minutes.
- **Last rider standing:** no respawns. The last rider moving wins the round, and the first to win 5 rounds wins the match.

## Features

- **6 arenas**, each with its own layout and hazards:
  - **Open Grid:** a wide floor with ramps, boost lanes and a corner-to-corner portal.
  - **City Blocks:** streets between towers, with energy gates that close the side streets on a timer.
  - **Fortress:** a central tower, walled corners and sliding walls.
  - **Neon Stadium:** a ring of pillars, four gates that open in turn, and boost lanes on the straights.
  - **Red Canyon:** three long lanes split by rock walls, with sliding walls and crossing portals.
  - **Crystal Spires:** a forest of glowing crystal towers, with two pairs of portals.
- **Night or day:** play under the neon night look or the bright Daylight look.
- **Moves:** jump over walls, boost, brake, and shunt sideways into rivals.
- **5 power-ups** from mystery boxes:
  - **Ghost:** ride through light walls.
  - **Mega trail:** a tall, thick wall nobody can jump.
  - **Shield:** survive one crash.
  - **Slow-mo:** rivals at half speed.
  - **Wipe:** erase every rival's wall.
- **Setup choices:**
  - 6 camera views: chase, close, drone, cockpit, side and overhead.
  - Trail length: endless, long or short.
  - Arena size: small, medium or large.
  - Handling: Arcade or Pro (drifty).
- **Plays everywhere:**
  - Keyboard with keys you can change.
  - Xbox and PlayStation controllers.
  - Touch controls on phones held sideways.
  - Phone as a gamepad: scan a QR code and your phone controls the game on the PC.
- **Installs like an app:** add it to your home screen or desktop. It starts offline and updates itself.
- **Online lobby:** player list, ready checks, lobby chat, kick, and public or private rooms.
- **Sound:** synthesized music and sound effects.

## Controls

| Action | Keyboard | Controller |
|---|---|---|
| Steer | ← → or A D | Left stick / D-pad |
| Jump | ↑ or W | A / ✕ |
| Brake | ↓ or S | Left trigger |
| Boost | Space | Right trigger |
| Shunt left / right | Q / E | Left / right bumper |
| Use power-up | F | X / □ |
| Change camera | V | Y / △ |
| Scores | Tab (hold) | View / Select (hold) |
| Pause | Esc or P | Menu / Start |

You can change every key in **Settings → Keys**. On phones, the on-screen buttons appear by themselves.

## How online play works

1. One player presses **Host a room** and shares the room code or invite link.
2. Friends enter the code, follow the link, pick the room from the **Open rooms** list, or press **Quick match**.
3. Everyone presses **Ready**, then the host starts the match.

Players connect to each other directly (WebRTC through PeerJS) when their networks allow it. When a direct link can't be made, for example on some mobile or school networks, the game falls back to a relay over secure WebSockets (MQTT). The host's game runs the match and sends the state to everyone else, so all players see the same thing.

Players on GitHub Pages, Netlify and itch.io all share the same rooms.

## Where to play

| Where | Link |
|---|---|
| GitHub Pages (main) | https://daksh00178392.github.io/lightline/ |
| Netlify mirror | https://lightline-arena.netlify.app/ |
| itch.io | Coming soon (beta) |

## Project files

| Path | What it is |
|---|---|
| `index.html`, `sw.js`, `manifest.webmanifest`, `icon-*.png` | The live website. GitHub Pages and Netlify serve this folder. |
| `source/lightline.html` | The whole game source, in one self-contained page (Three.js r128). |
| `source/build-site.sh` | Run `sh source/build-site.sh` to rebuild `index.html` and `sw.js` from the source. |
| `source/build-itch.sh` | Builds the itch.io upload, `itch/lightline-itch.zip`. |
| `source/make-icons.py` | Makes the app icons from `source/logo.jpg` (needs Pillow). |
| `source/sw.template.js` | The service worker template, for offline start and auto-update. |
| `itch/` | The itch.io upload, the page guide, the cover and the screenshots. |
| `media/` | The trailer and its poster image. |

## Built with

- [Three.js](https://threejs.org/) for 3D graphics
- [PeerJS](https://peerjs.com/) for direct online connections (WebRTC)
- [MQTT.js](https://github.com/mqttjs/MQTT.js) for the relay fallback, using public HiveMQ and EMQX brokers
- [qrcode-generator](https://github.com/kazuhikoarase/qrcode-generator) for the phone-controller QR code
- The Web Audio API for synthesized sound

## Feedback

Lightline is in **beta**. If you find a bug, have lag, or have an idea, please [open an issue](https://github.com/DAKSH00178392/lightline/issues).
