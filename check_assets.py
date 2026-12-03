# Run inside the project folder:  python check_assets.py
# Lists every photo, video and audio file the website expects and tells you what is missing
# or spelled with the wrong upper/lower case (GitHub Pages is case-sensitive).
import os

EXPECTED = (
    [f"images/childhood/childhood-{i:02d}.jpg" for i in range(1, 6)]
    + [f"images/diploma/diploma-{i:02d}.jpg" for i in range(1, 11)]
    + [f"images/b.tech/b.tech-{i:02d}.jpg" for i in range(1, 8)]
    + ["images/hero-portrait.webp", "videos/btech-memories.mp4", "audio/Happy-Birthday.mp3", "index.html"]
)

def exact_exists(path):
    cur = "."
    for part in path.split("/"):
        if part not in os.listdir(cur):
            return False
        cur = os.path.join(cur, part)
    return os.path.isfile(cur)

def case_insensitive_match(path):
    cur = "."
    for part in path.split("/"):
        names = {n.lower(): n for n in os.listdir(cur)} if os.path.isdir(cur) else {}
        if part.lower() not in names:
            return None
        cur = os.path.join(cur, names[part.lower()])
    return cur[2:] if os.path.isfile(cur) else None

bad = 0
for p in EXPECTED:
    if exact_exists(p):
        continue
    bad += 1
    near = case_insensitive_match(p)
    print(("WRONG CASE  " + p + "  ->  found as  " + near) if near else ("MISSING     " + p))
print("\nAll %d expected files are present with the right names." % len(EXPECTED) if not bad else "\n%d problem(s) found." % bad)
