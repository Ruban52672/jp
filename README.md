# The Story of JP – birthday documentary website

A static website: no build step, no npm, no framework. `index.html` is the entry point and loads `css/style.css` and `js/main.js`, so keep those folders next to it.

```
index.html            (page markup)
css/style.css         (all styling, including the embedded Bright Rainbow font)
js/main.js            (all animations, photo reveals, music and video)
check.html            (asset checker: open it on your live site)
.nojekyll
images/childhood/  images/diploma/  images/b.tech/  images/hero-portrait.webp
videos/btech-memories.mp4
audio/Happy-Birthday.mp3
serve.py  start-windows.bat  start-mac-linux.sh   (optional local helpers)
```

## Run locally
- Double-click `index.html`, or
- run `python serve.py` (or `start-windows.bat` / `./start-mac-linux.sh`) and open http://localhost:8000

## Deploy on GitHub Pages
1. Put **all** of these files in the **root** of the repository, so `index.html` sits at the top level with the `images`, `videos` and `audio` folders next to it.
2. Go to **Settings → Pages → Build and deployment → Source: Deploy from a branch**, choose branch `main` and folder `/ (root)`, then Save.
3. After about a minute the site is live at `https://<your-username>.github.io/<repo-name>/`.
   Opening `index.html` inside github.com only shows its source code. It does not run the site, so use the Pages link.

## Replace photos
Overwrite the files in `images/…` using the same file names (lower case, `.jpg`). Paths are case-sensitive on GitHub.
Captions and layout are in the `CONFIG` and `LAYOUT` blocks near the top of the script in `index.html`.

## If a photo, the video or the music does not show
Run `python check_assets.py` in the project folder. It lists every file the site expects and tells you which are
MISSING or spelled with the WRONG CASE (for example `Childhood-01.JPG` instead of `childhood-01.jpg`).
Open the browser console (F12) too: the page logs `[JP] photo/video/audio not found: <path>` for each missing file.
The page also tries common alternatives automatically (`btech` / `b.tech`, `.JPG` / `.jpeg` / `.png` / `.webp`, `video/`, `music/`).
