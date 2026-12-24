# Lantern Quest

An old-school pixel-art RPG for kids, with a gentle Christian faith theme. Name three heroes, win back a stolen light, bring the songs back to a snowy mountain town, and find out who stopped the river in the red desert.

**Play: https://mburleson33.github.io/lantern-quest/**

Plays in any modern browser, on a phone, tablet or computer. The game always plays sideways, even if the phone is held upright.

## Play it on your computer

Open `index.html` in a browser. There is nothing to install or build.

## What's here

- `index.html`: the whole game (maps, story, battles, music and menus)
- `art/`: all of the pictures. To change one, save a new picture with the same file name and about the same size and shape.

- `fonts/`: Pixelify Sans, used under the SIL Open Font License
- `manifest.webmanifest`: the app's name and icon when it is installed
- `sw.js`: keeps a copy on the device, so the game works without the internet

## Put it on a phone or tablet

- **iPhone or iPad:** open the link in Safari, tap Share, then Add to Home Screen.
- **Android:** open the link in Chrome, tap the menu, then Install app or Add to Home screen.

Open it once with the internet on and give it a minute to save itself. After that it works anywhere. New versions arrive by themselves the next time it is opened with a connection. New pictures can take one more opening to show up.

## Controls

| | Move | Talk, open, choose | Menu or back |
|---|---|---|---|
| Touch | Walking pad, or tap where to go | Tap | Menu button |
| Keyboard | Arrow keys | Enter | Escape |

The game saves in the browser it is played in, so each device has its own save. On iPhone and iPad, the home screen app and Safari keep separate saves, so add it to the home screen first.

Bible verses are from the World English Bible, which is in the public domain.

After changing a picture in `art/`, run `python3 tools/make-sw.py` so devices know to download the new one.
