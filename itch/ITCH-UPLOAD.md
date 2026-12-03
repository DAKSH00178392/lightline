# Putting Lightline on itch.io (beta)

Files in this folder:

- `lightline-itch.zip`: the game, ready to upload
- `page/cover-630x500.png`: the cover image
- `page/screenshot-*.png`: five 1280×720 screenshots

## 1. Create the project

1. Sign in at itch.io, open your account menu, and choose **Upload new project**.
2. Fill in the form:

| Field | What to enter |
|---|---|
| Title | Lightline |
| Project URL | `lightline` (gives you yourname.itch.io/lightline) |
| Short description or tagline | Neon light-cycle battles in 3D. Cut rivals off with your light wall, online or split screen. |
| Classification | Games |
| Kind of project | **HTML** |
| Release status | **In development** |
| Pricing | **No payments** (or "$0 or donate" if you want tips) |

## 2. Upload the game

1. Under **Uploads**, choose **Upload files** and pick `lightline-itch.zip`.
2. Tick **This file will be played in the browser**.

## 3. Embed options (the box that appears after upload)

| Setting | Value |
|---|---|
| Embed in page | Manually set size: **1280 × 720** |
| Mobile friendly | **On**. Orientation: **Landscape** |
| Automatically start on page load | **On** |
| Fullscreen button | **On** |
| Enable scrollbars | Off |
| SharedArrayBuffer support | Off |

## 4. Description (paste into "Description")

> **Lightline** is a 3D neon light-cycle arena. Every rider leaves a glowing wall behind them. Touch any wall and you crash, so steer, jump, boost and shunt your way into cutting everyone else off.
>
> **Modes**
> - **Online:** Quick match, a public room list, or private rooms with a code. Ready up, chat in the lobby, and bots fill empty places.
> - **Split screen:** 2 players on one PC (keyboard, controllers, or each player's phone as a controller).
> - **Solo:** you against 3 bots on easy, normal or hard.
>
> **Features**
> - Kill points with respawns, or last rider standing
> - 6 maps (Grid, City Blocks, Fortress, Stadium, Canyon, Spires) with moving walls, gates, portals, jump pads and ramps
> - Jump, boost, brake, shunt and power-ups
> - 6 camera views, Neon night or Daylight look
> - Plays on phones (landscape touch controls), keyboard and Xbox/PlayStation controllers
> - Use your phone as a gamepad for the PC by scanning a QR code
>
> **Controls (keyboard):** arrows or A/D steer · W jump · S brake · Space boost · Q/E shunt · F power-up · V camera · Tab scores · Esc pause. All keys can be changed in Settings.
>
> This is a **beta**. Please leave a comment with bugs, lag, or ideas!

## 5. Details

| Field | Value |
|---|---|
| Genre | Action (or Racing) |
| Tags | multiplayer, 3d, neon, arcade, racing, local-multiplayer, split-screen, browser, mobile |
| Cover image | `page/cover-630x500.png` |
| Screenshots | all five `page/screenshot-*.png` |
| Comments | **Enabled** (this is where testers send feedback) |
| Visibility | **Draft** first. Press "View page", play a match, then switch to **Public** |

## 6. Tell Claude the page address

Once the page exists (for example `https://yourname.itch.io/lightline`), send the link. Claude will put it into the game so the "Send feedback or report a bug" link in the menu goes straight to your page, then rebuild the zip for you to re-upload.

## Updating the game later

Run `sh build-itch.sh`, then on the itch project page **Edit game → Uploads**, delete the old zip, and upload the new `lightline-itch.zip` (tick "played in the browser" again). Online rooms are shared with the website versions, so players on itch, GitHub Pages and Netlify can play together.
