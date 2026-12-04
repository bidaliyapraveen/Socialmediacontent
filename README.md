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
