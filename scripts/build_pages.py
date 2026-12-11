import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = ("index.html","style.css","studio.js","algorithms.js","logo.svg","robots.txt","sitemap.xml","LICENSE")

def build(output):
    output = Path(output)
    output.mkdir(parents=True,exist_ok=False)
    for name in FILES:
        source=ROOT/name if name=="LICENSE" else ROOT/"web"/name
        if source.is_symlink() or not source.is_file():
            raise ValueError("Missing or invalid source: "+name)
        shutil.copyfile(source,output/name)
    sha=subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT,text=True).strip()
    (output/"build-info.json").write_text(json.dumps({"commit":sha,"scope":"client-only"},indent=2)+"\n")
    assert {p.name for p in output.iterdir()}==set(FILES)|{"build-info.json"}
    print("PASS nine-file static allowlist",sha)
    return sha

if __name__=="__main__":
    build(sys.argv[1])
