# Nestique — Instagram banners

Claude posts one banner from this repo to Instagram (@nestique_stay) every day via Buffer, and only from here.

- `banners/feed/` — 1080×1350 feed banners. Posted in file-name order (01, 02, …); each is used once.
- `banners/stories/` — matching 9:16 story versions (`<same name>-story.jpg`). Posted the same day with a link sticker to nestiquestay.com, so "Book Now" lands on the website.
- `captions.json` — caption and alt text per feed banner. A banner without an entry gets a caption written from the stay details on nestiquestay.com.

To add more: drop new `.jpg` files into `banners/feed/` (4:5, 1080×1350), numbered after the last one, plus an optional `-story.jpg` in `banners/stories/`.

## Design rules for every banner
- Use photos that logically match the headline (e.g. "mountain views" → a photo where mountains are clearly visible).
- Keep angles natural and straight (verticals vertical, horizons level).
- The main subject and the message must both be clearly visible — text never hides what the headline talks about.

## How posting works (from 4 Dec 2026)
Nothing is made in advance. Each scheduled run **designs a brand-new post at posting time**, saves it here, publishes it and sends it to Praveen:
- **Banners:** twice a day (about 11:23 AM and 7:23 PM IST). Every banner has a unique layout, an aesthetic, clean design and a slogan never used before.
- **Reels:** once a week (Friday, about 6:43 PM IST), with original background music.
- `log.json` is the history of everything posted (stay, photo, layout, slogan) and keeps each new post unique.
- `refs/` holds Praveen's reference designs. Pinterest and other design references can be used too.
- `tools/` has the scripts: `enhance.py` (straighten + enhance photos), `build.py`/`build2.py` (banner examples and brand helpers), `reel.py` + `music.py` (Reels with original music).
- Banners `02`–`12` in `banners/feed` were designed earlier and are kept as examples of past layouts.
