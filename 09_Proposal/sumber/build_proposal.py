"""Build 09_Proposal/PROPOSAL_BROVER_DRAFT.md from PROPOSAL_SOURCE.md: numbers [@key] citations in order of first use (Vancouver), lists only cited references from refs.py, and counts words per template section."""
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from refs import REFS
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "PROPOSAL_SOURCE.md"), encoding="utf-8").read()
order = []
for k in re.findall(r"\[@([a-z_0-9]+)\]", src):
    assert k in REFS, k
    if k not in order:
        order.append(k)
num = {k: i + 1 for i, k in enumerate(order)}
# merge adjacent citations: [@a] [@b] -> [1, 2]
def merge(m):
    keys = re.findall(r"@([a-z_0-9]+)", m.group(0))
    return "[" + ", ".join(str(x) for x in sorted(num[k] for k in keys)) + "]"
out = re.sub(r"\[@[a-z_0-9]+\](?:\s*\[@[a-z_0-9]+\])*", merge, src)

def words(s):
    s = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", s)
    s = re.sub(r"\[[0-9, ]+\]", " ", s)
    s = re.sub(r"\|\s*:?-+:?\s*", " ", s)
    s = re.sub(r"[|*#`>]", " ", s)
    return len([w for w in s.split() if re.search(r"[0-9A-Za-zÀ-ÿ]", w)])

counts = {}
for key, body in re.findall(r"<!-- WORDS:(\w+) -->(.*?)<!-- /WORDS -->", out, flags=re.S):
    counts[key] = words(body)
out = re.sub(r"<!-- /?WORDS(:\w+)? -->\n?", "", out)
refs = "\n".join(f"{i + 1}. {REFS[k]}" for i, k in enumerate(order))
bab2 = counts["s21"] + counts["s22"] + counts["s23"] + counts["s24"]
table = f"""
---

## Hitungan Kata

Dihitung otomatis tanpa nomor sitasi dan sintaks gambar; isi tabel ikut dihitung.

| Bagian | Batas Template | Jumlah Kata |
| :--- | :-: | :-: |
| 1. Executive Summary | 500 | {counts['es']} |
| 2.1 Deskripsi permasalahan dan target pengguna | bagian dari 1.000 | {counts['s21']} |
| 2.2 Solusi dan teknologi | 500 | {counts['s22']} |
| 2.3 Arsitektur dan cara kerja | 250 | {counts['s23']} |
| 2.4 Pasar, model bisnis, dan hilirisasi | 250 | {counts['s24']} |
| **Total Bab 2** | **1.000** | **{bab2}** |
| 4.2 Peta jalan dan target TKT | 250 | {counts['s42']} |
"""
out = out.replace("<!-- REFS -->", refs + "\n" + table)
open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "PROPOSAL_BROVER_DRAFT.md"), "w", encoding="utf-8").write(out)
print(counts, "bab2", bab2, "refs", len(order))
