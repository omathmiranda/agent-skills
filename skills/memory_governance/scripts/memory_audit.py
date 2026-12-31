#!/usr/bin/env python3
"""Read-only audit of two-layer memory. Never edits anything.
Usage: memory_audit.py [~/MEMORY.md] [~/memory/topics]
Reports sizes, long entries, likely expired deadlines and coarse duplicates."""
import re, sys
from pathlib import Path
from datetime import date

mem = Path(sys.argv[1] if len(sys.argv) > 1 else "~/MEMORY.md").expanduser()
topics = Path(sys.argv[2] if len(sys.argv) > 2 else "~/memory/topics").expanduser()
today = date.today()

text = mem.read_text(encoding="utf-8", errors="replace")
size = len(text.encode())
print(f"MEMORY.md: {size} bytes (reference target: ~8000) {'ABOVE' if size>8000 else 'ok'}")
bullets = [l for l in text.splitlines() if l.strip().startswith("- ")]
print(f"entries: {len(bullets)}; >600 chars: {sum(1 for b in bullets if len(b)>600)}; >1000: {sum(1 for b in bullets if len(b)>1000)}")
# datas passadas citadas como prazo/vencimento (heurística, só para revisão humana)
pat = re.compile(r"(due|vence|deadline|until|até|valid until|expira)[^\n]{0,40}?(\d{1,2}) (January|February|March|April|May|June|July|August|September|October|November|December) (20\d\d)", re.I)
months = {m:i+1 for i,m in enumerate(["January","February","March","April","May","June","July","August","September","October","November","December"])}
stale = []
for m in pat.finditer(text):
    try:
        d = date(int(m.group(4)), months[m.group(3)], int(m.group(2)))
    except ValueError:
        continue
    if d < today:
        stale.append((str(d), m.group(0)[:80]))
print(f"possibly expired deadlines cited: {len(stale)}")
for d, s in stale[:10]:
    print(f"  {d}: {s}")
# duplicatas grosseiras por início normalizado
seen = {}
for b in bullets:
    key = re.sub(r"[^a-zà-ÿ0-9 ]", "", b.lower())[:60]
    seen[key] = seen.get(key, 0) + 1
dups = [k for k, v in seen.items() if v > 1]
print(f"repeated entry openings: {len(dups)}")
if topics.is_dir():
    files = sorted(topics.glob("*.md"), key=lambda p: -p.stat().st_size)
    print(f"topic files: {len(files)}, total {sum(p.stat().st_size for p in files)} bytes")
    for p in files[:8]:
        flag = " ABOVE de 10KB" if p.stat().st_size > 10240 else ""
        print(f"  {p.name}: {p.stat().st_size}{flag}")
print("Somente leitura: nada foi alterado. GC proposes, the user confirms.")
