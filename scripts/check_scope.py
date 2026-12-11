from pathlib import Path
import re
import subprocess
from urllib.parse import unquote,urlsplit

ROOT=Path(__file__).resolve().parents[1]
paths=subprocess.check_output(["git","ls-files","-z"],cwd=ROOT).decode().split("\0")
bad=[];links=0
for item in filter(None,paths):
    p=ROOT/item
    if p.suffix.lower() not in {".m",".md",".js",".mjs",".json",".html",".css",".svg",".xml",".txt",".py",".yml",".yaml"} and item not in {".gitignore","LICENSE","CITATION.cff"}:
        bad.append(item)
    if any(part.lower() in {"vendor","data","outputs","recordings","digital-image-processing-master"} for part in Path(item).parts):
        bad.append(item)
    if p.suffix==".md":
        for target in re.findall(r"!?\[[^\]\n]*\]\(([^\s)]+)\)",p.read_text()):
            url=urlsplit(target)
            if url.scheme or url.netloc or not url.path:continue
            links+=1
            dest=(p.parent/unquote(url.path)).resolve()
            if not dest.is_relative_to(ROOT) or not dest.exists():bad.append(item+": "+target)
assert not bad,bad
print(f"PASS tracked scope and {links} internal Markdown links")
