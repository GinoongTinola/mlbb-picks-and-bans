"""
MLBB Hero Portrait + Voice Line Downloader
==========================================
Run this BEFORE pushing to GitHub.
Downloads files into heroes/images/ and heroes/audio/
matching the filenames expected by overlay.html and controller.html.

Usage:
    pip install requests
    python download_heroes.py

Output:
    heroes/images/Akai.jpg
    heroes/images/Aldous.jpg
    ...
    heroes/audio/Akai.ogg
    heroes/audio/Aldous.ogg
    ...
    heroes/manifest.json
"""

import requests, os, time, json
from pathlib import Path

IMG_DIR   = Path("heroes/images")
AUDIO_DIR = Path("heroes/audio")
IMG_DIR.mkdir(parents=True, exist_ok=True)
AUDIO_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36"}

HEROES = [
    "Aamon","Akai","Aldous","Alice","Alpha","Alucard","Angela","Argus","Arlott",
    "Atlas","Aulus","Aurora","Badang","Balmond","Bane","Barats","Baxia","Beatrix",
    "Belerick","Benedetta","Brody","Bruno","Carmilla","Cecilion","Chang'e","Chip",
    "Chou","Cici","Claude","Clint","Cyclops","Diggie","Dyrroth","Edith","Esmeralda",
    "Estes","Eudora","Fanny","Faramis","Floryn","Franco","Fredrinn","Freya",
    "Gatotkaca","Gloo","Gord","Granger","Grock","Guinevere","Gusion","Hanabi",
    "Hanzo","Harith","Harley","Hayabusa","Helcurt","Hilda","Hylos","Irithel",
    "Ixia","Jawhead","Johnson","Joy","Julian","Kadita","Kagura","Kaja","Kalea",
    "Karina","Karrie","Khaleed","Khufra","Kimmy","Lancelot","Lapu-Lapu","Layla",
    "Leomord","Lesley","Ling","Lolita","Lukas","Lunox","Luo Yi","Lylia","Marcel",
    "Martis","Masha","Mathilda","Melissa","Minotaur","Minsitthar","Miya","Moskov",
    "Nana","Natalia","Natan","Nolan","Novaria","Obsidia","Odette","Paquito",
    "Pharsa","Phoveus","Popol and Kupa","Rafaela","Roger","Ruby","Saber","Selena",
    "Silvanna","Sora","Sun","Suyou","Terizla","Thamuz","Tigreal","Uranus","Vale",
    "Valentina","Valir","Vexana","Wanwan","X.Borg","Xavier","Yi Sun-shin","Yin",
    "Yu Zhong","Yve","Zetian","Zhask","Zhuxin","Zilong",
]

# Filename used in the HTML files: name → safe file stem
def safe(name):
    return name.replace("'","").replace(" ","_").replace(".","")

FP = "https://mobile-legends.fandom.com/wiki/Special:FilePath/"
HERO_AUDIO = {
    "Aamon":"Audio1091-select.ogg","Akai":"Audio91-select.ogg",
    "Aldous":"Aldous.hero.select.ogg","Alice":"Alice.hero.select.ogg",
    "Alpha":"Alpha.hero.select.ogg","Alucard":"Alucard.hero.select.ogg",
    "Angela":"Angela.hero.select.ogg","Argus":"Argus.hero.select.ogg",
    "Arlott":"Audio1192-select.ogg","Atlas":"Atlas.hero.select.ogg",
    "Aulus":"Audio1081-select.ogg","Aurora":"Aurora.hero.select.ogg",
    "Badang":"Audio761-select.ogg","Balmond":"Balmond.hero.select.ogg",
    "Bane":"Bane.hero.select.ogg","Barats":"Audio1051-select.ogg",
    "Baxia":"Audio791-select.ogg","Beatrix":"Audio1051B-select.ogg",
    "Belerick":"Audio541-select.ogg","Benedetta":"Audio1041-select.ogg",
    "Brody":"Audio1031-select.ogg","Bruno":"Bruno.hero.select.ogg",
    "Carmilla":"Audio1011-select.ogg","Chang'e":"Audio711-select.ogg",
    "Cecilion":"Audio1001-select.ogg","Chip":"Audio1241-select.ogg",
    "Chou":"Chou.hero.select.ogg","Cici":"Audio1231-select.ogg",
    "Claude":"Claude.hero.select.ogg","Clint":"Clint.hero.select.ogg",
    "Cyclops":"Cyclops.hero.select.ogg","Diggie":"Diggie.hero.select.ogg",
    "Dyrroth":"Audio771-select.ogg","Edith":"Audio1111-select.ogg",
    "Esmeralda":"Audio731-select.ogg","Estes":"Estes.hero.select.ogg",
    "Eudora":"Eudora.hero.select.ogg","Fanny":"Fanny.hero.select.ogg",
    "Faramis":"Audio751-select.ogg","Floryn":"Audio1121-select.ogg",
    "Franco":"Franco.hero.select.ogg","Fredrinn":"Audio1171-select.ogg",
    "Freya":"Audio221-select.ogg","Gatotkaca":"Audio411-select.ogg",
    "Gloo":"Audio1041G-select.ogg","Gord":"Gord.hero.select.ogg",
    "Granger":"Audio741-select.ogg","Grock":"Audio521-select.ogg",
    "Guinevere":"Audio721-select.ogg","Gusion":"Gusion.hero.select.ogg",
    "Hanabi":"Audio591-select.ogg","Hanzo":"Audio671-select.ogg",
    "Harith":"Audio701-select.ogg","Harley":"Harley.hero.select.ogg",
    "Hayabusa":"Hayabusa.revamp.select.ogg","Helcurt":"Audio611-select.ogg",
    "Hilda":"Hilda.hero.select.ogg","Hylos":"Hylos.hero.select.ogg",
    "Irithel":"Audio431-select.ogg","Ixia":"Audio1211-select.ogg",
    "Jawhead":"Audio561-select.ogg","Johnson":"Johnson.hero.select.ogg",
    "Joy":"Audio1181-select.ogg","Julian":"Audio1161-select.ogg",
    "Kadita":"Audio681-select.ogg","Kagura":"Kagura.revamp.select.ogg",
    "Kaja":"Audio641-select.ogg","Kalea":"Audio1251-select.ogg",
    "Karina":"Karina.hero.select.ogg","Karrie":"Karrie.hero.select.ogg",
    "Khaleed":"Audio1021-select.ogg","Khufra":"Audio751K-select.ogg",
    "Kimmy":"Audio691-select.ogg","Lancelot":"Audio476-select.ogg",
    "Lapu-Lapu":"Audio371-select.ogg","Layla":"Layla.hero.select.ogg",
    "Leomord":"Audio571-select.ogg","Lesley":"Audio541L-select.ogg",
    "Ling":"Audio841-select.ogg","Lolita":"Lolita.hero.select.ogg",
    "Lukas":"Audio1261-select.ogg","Lunox":"Audio661-select.ogg",
    "Luo Yi":"Audio851-select.ogg","Lylia":"Audio811-select.ogg",
    "Marcel":"Audio1271-select.ogg","Martis":"Audio631-select.ogg",
    "Masha":"Audio801-select.ogg","Mathilda":"Audio1061-select.ogg",
    "Melissa":"Audio1141-select.ogg","Minotaur":"Minotaur.hero.select.ogg",
    "Minsitthar":"Audio651-select.ogg","Miya":"Miya.hero.select.ogg",
    "Moskov":"Moskov.hero.select.ogg","Nana":"Nana.hero.select.ogg",
    "Natalia":"Natalia.hero.select.ogg","Natan":"Audio1071-select.ogg",
    "Nolan":"Audio1221-select.ogg","Novaria":"Audio1201-select.ogg",
    "Obsidia":"Audio1281-select.ogg","Odette":"Odette.hero.select.ogg",
    "Paquito":"Audio1031P-select.ogg","Pharsa":"Audio601-select.ogg",
    "Phoveus":"Audio1061P-select.ogg","Popol and Kupa":"Audio901-select.ogg",
    "Rafaela":"Rafaela.hero.select.ogg","Roger":"Roger.hero.select.ogg",
    "Ruby":"Ruby.hero.select.ogg","Saber":"Saber.hero.select.ogg",
    "Selena":"Audio711S-select.ogg","Silvanna":"Audio861-select.ogg",
    "Sora":"Audio1291-select.ogg","Sun":"Sun.hero.select.ogg",
    "Suyou":"Audio1301-select.ogg","Terizla":"Audio771T-select.ogg",
    "Thamuz":"Audio781-select.ogg","Tigreal":"Tigreal.hero.select.ogg",
    "Uranus":"Audio581-select.ogg","Vale":"Vale.hero.select.ogg",
    "Valentina":"Audio1101-select.ogg","Valir":"Audio761V-select.ogg",
    "Vexana":"Vexana.hero.select.ogg","Wanwan":"Audio821-select.ogg",
    "X.Borg":"Audio761X-select.ogg","Xavier":"Audio1151-select.ogg",
    "Yi Sun-shin":"Audio301-select.ogg","Yin":"Audio1131-select.ogg",
    "Yu Zhong":"Audio871-select.ogg","Yve":"Audio881-select.ogg",
    "Zetian":"Audio1311-select.ogg","Zhask":"Zhask.hero.select.ogg",
    "Zhuxin":"Audio1255-select.ogg","Zilong":"Zilong.hero.select.ogg",
}

def dl(url, dest, label):
    if dest.exists():
        print(f"  ⏭  {label}")
        return True
    try:
        r = requests.get(url, headers=HEADERS, timeout=15, allow_redirects=True)
        if r.status_code == 200 and len(r.content) > 500:
            dest.write_bytes(r.content)
            print(f"  ✓  {label} ({len(r.content)//1024}KB)")
            return True
        print(f"  ✗  {label} — HTTP {r.status_code}")
        return False
    except Exception as e:
        print(f"  ✗  {label} — {e}")
        return False

# ── Step 1: Images from Moonton MAPI ─────────────────────────────────────
print("="*56)
print("STEP 1 — Hero portraits (Moonton MAPI)")
print("="*56)
mapi_map = {}
try:
    r = requests.get("https://mapi.mobilelegends.com/hero/list?language=en",
                     headers=HEADERS, timeout=15)
    for h in r.json().get("data",[]):
        if h.get("name") and h.get("key"):
            url = h["key"]
            if url.startswith("//"): url = "https:" + url
            mapi_map[h["name"].lower()] = url
    print(f"  ✓  {len(mapi_map)} heroes from MAPI\n")
except Exception as e:
    print(f"  ✗  MAPI failed ({e}) — using fandom fallback\n")

img_ok, img_fail = [], []
for hero in HEROES:
    s = safe(hero)
    url = mapi_map.get(hero.lower())
    if url:
        ok = dl(url, IMG_DIR/f"{s}.jpg", hero)
    else:
        fname = hero.replace(" ","_").replace("'","%27")
        ok = dl(f"https://mobile-legends.fandom.com/wiki/Special:FilePath/{fname}.png",
                IMG_DIR/f"{s}.png", hero)
    (img_ok if ok else img_fail).append(hero)
    time.sleep(0.3)

# ── Step 2: Audio from fandom wiki ───────────────────────────────────────
print(f"\n{'='*56}")
print("STEP 2 — Select voice lines (fandom wiki)")
print("="*56)
aud_ok, aud_fail = [], []
for hero in HEROES:
    fname = HERO_AUDIO.get(hero)
    if not fname:
        print(f"  ?  {hero} — no audio mapped")
        aud_fail.append(hero); continue
    ok = dl(FP+fname, AUDIO_DIR/f"{safe(hero)}.ogg", hero)
    (aud_ok if ok else aud_fail).append(hero)
    time.sleep(0.4)

# ── Step 3: manifest.json ─────────────────────────────────────────────────
print(f"\n{'='*56}")
print("STEP 3 — manifest.json")
print("="*56)
manifest = {}
for hero in HEROES:
    s = safe(hero)
    img = next((str(IMG_DIR/f"{s}.{e}") for e in ("jpg","png","jpeg","webp")
                if (IMG_DIR/f"{s}.{e}").exists()), None)
    aud = str(AUDIO_DIR/f"{s}.ogg") if (AUDIO_DIR/f"{s}.ogg").exists() else None
    manifest[hero] = {"image": img, "audio": aud}
with open("heroes/manifest.json","w") as f:
    json.dump(manifest, f, indent=2, ensure_ascii=False)
print("  ✓  heroes/manifest.json")

print(f"\n{'='*56}")
print("SUMMARY")
print("="*56)
print(f"  Images : {len(img_ok)}/{len(HEROES)} OK" + (f"  FAILED: {img_fail}" if img_fail else ""))
print(f"  Audio  : {len(aud_ok)}/{len(HEROES)} OK" + (f"  FAILED: {aud_fail}" if aud_fail else ""))
print(f"\nNow run: git add heroes/ && git commit -m 'Add assets' && git push")
