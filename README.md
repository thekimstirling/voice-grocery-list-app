# Voice Grocery List

A phone app for speaking your grocery list. It sorts items by store section (Produce, Dairy, Frozen and so on) and gives you checkboxes for shopping. It installs to an Android home screen as a web app (PWA) and saves everything on the phone.

## Features
- **Voice entry:** say "milk, a dozen eggs, two pounds ground beef" and the app splits it into items. You check the split before adding.
- **Aisle sorting:** items are grouped into sections. Anything unknown goes to "Other". Tap it to pick a section, and the app remembers your choice.
- **Two views:** "Whole list" shows everything; "Left to get" shows only what isn't checked off.
- **Roll forward:** "Done shopping" clears checked items, and everything else carries over marked "From last trip". "Couldn't find it" sets an item aside for the next trip.
- **Weekly staples:** star items you buy often. When you open the app after starting a new list, it asks which staples you need.
- **Extras:** works offline in the store, keep-screen-on option, undo, and backup/restore to a file.

## Project layout
| Path | What it is |
|---|---|
| `src/app.html` | The whole app: layout, styles and code |
| `public/` | Manifest, offline service worker and icons, copied into the build as they are |
| `build.py` | Builds `dist/` (to upload) and `preview/` (a demo with sample items) |

## Build and install
1. Run `python3 build.py`.
2. Upload everything in `dist/` to a host that serves HTTPS (for example Netlify Drop or GitHub Pages).
3. Open the site in Chrome on Android, then choose ⋮ → **Add to Home screen** / **Install app**.
4. Allow the microphone the first time you tap the mic.

## Publishing with GitHub Pages
`.github/workflows/pages.yml` builds the app and publishes `dist/` every time `main` changes. To switch it on:
1. **Settings → Pages → Build and deployment → Source: GitHub Actions.**
2. On a free GitHub plan, Pages needs the repository to be **public** (Settings → General → Danger Zone → Change visibility). Your list is stored on your phone, not in the code, so making the code public doesn't expose your list.
3. Then go to **Actions → Publish to GitHub Pages → Run workflow** (or push any change). The site address is `https://thekimstirling.github.io/voice-grocery-list-app/`.
