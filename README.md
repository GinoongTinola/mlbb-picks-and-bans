# MLBB Picks & Bans

> Draft overlay and controller tool for Mobile Legends: Bang Bang tournaments.

**Live site:** https://GinoongTinola.github.io/mlbb-picks-and-bans

---

## Pages

| Page | URL | Purpose |
|------|-----|---------|
| Landing | `/` | Links to both tools |
| Controller | `/controller.html` | Pick/ban heroes — open on caster machine |
| Overlay | `/overlay.html` | Add as Browser Source in OBS (1920×1080) |

---

## Setup (first time)

### 1. Clone the repo
```bash
git clone https://github.com/GinoongTinola/mlbb-picks-and-bans.git
cd mlbb-picks-and-bans
```

### 2. Download hero assets
```bash
pip install requests
python download_heroes.py
```
This downloads all 132 hero portraits and select voice lines into `heroes/`.

### 3. Push to GitHub
```bash
git add .
git commit -m "Add hero assets"
git push origin main
```

### 4. Enable GitHub Pages
- Go to repo **Settings → Pages**
- Source: **Deploy from branch** → `main` → `/ (root)`
- Save — site will be live in ~1 minute

---

## Folder structure

```
mlbb-picks-and-bans/
  index.html              ← landing page
  overlay.html            ← OBS browser source
  controller.html         ← caster pick/ban interface
  download_heroes.py      ← run once to download assets
  heroes/
    images/               ← Akai.jpg, Aldous.jpg ...
    audio/                ← Akai.ogg, Aldous.ogg ...
    manifest.json
```

---

## Adding a new hero

1. Add the hero entry to `HEROES` in both `overlay.html` and `controller.html`
2. Add the audio filename to `HERO_AUDIO` in `download_heroes.py`
3. Re-run `python download_heroes.py` (skips existing files)
4. `git add . && git commit -m "Add [HeroName]" && git push`

---

## OBS setup

1. Add **Browser Source** in OBS
2. URL: `https://GinoongTinola.github.io/mlbb-picks-and-bans/overlay.html`
3. Width: `1920` Height: `1080`
4. ✅ Shutdown source when not visible
5. Open `controller.html` in a separate browser tab on the same machine

The controller and overlay communicate via `localStorage` — they must be on the **same machine** or same browser session.
