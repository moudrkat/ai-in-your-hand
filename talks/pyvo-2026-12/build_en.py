"""index.html (Czech) -> index-en.html: swap whole text nodes by en_map.TEXT and a few script strings by en_map.SCRIPT.
Prints map entries that matched nothing and visible Czech text left untranslated (hidden slides are skipped).

    python3 build_en.py
"""
import re
from en_map import SCRIPT, TEXT

src = open("index.html", encoding="utf-8").read()
used = set()


def swap_text(chunk):
    def one(m):
        raw = m.group(1)
        key = raw.strip()
        if key in TEXT:
            used.add(key)
            lead = raw[:len(raw) - len(raw.lstrip())]
            tail = raw[len(raw.rstrip()):]
            return ">" + lead + TEXT[key] + tail + "<"
        if "(" not in raw and re.search(r"\d,\d", raw):   # Czech decimal comma -> point, outside code
            return ">" + re.sub(r"(\d),(\d)", r"\1.\2", raw) + "<"
        return m.group(0)
    return re.sub(r">([^<>]+)<", one, chunk)


# leave <script> and <style> bodies alone for the text pass
parts = re.split(r"(<script\b.*?</script>|<style\b.*?</style>)", src, flags=re.S)
out = "".join(p if p.startswith(("<script", "<style")) else swap_text(p) for p in parts)
for a, b in SCRIPT.items():
    if a in out:
        used.add(a)
        out = out.replace(a, b)
# a language switch: L jumps to the Czech deck on the same slide
out = out.replace("</body>", "<script>addEventListener('keydown',e=>{if(e.key==='l'||e.key==='L')location.href='index.html'+location.hash})</script></body>", 1)
open("index-en.html", "w", encoding="utf-8").write(out)

unused = [k for k in list(TEXT) + list(SCRIPT) if k not in used]
print("unused map entries:", len(unused))
for k in unused:
    print("   ", repr(k[:70]))
# Czech still visible on shown slides
cz = re.compile(r"[áčďéěíňóřšťúůýžÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ]")
secs = re.split(r"(<section\b[^>]*>)", out)
left = []
for i in range(1, len(secs), 2):
    if "skryty" in secs[i]:
        continue
    body = re.sub(r"<script\b.*?</script>|<style\b.*?</style>", "", secs[i + 1], flags=re.S)
    for t in re.findall(r">([^<>]+)<", body):
        t = t.strip()
        if cz.search(t) and t not in left:
            left.append(t)
print("Czech left on visible slides:", len(left))
for t in left:
    print("   ", repr(t[:90]))
