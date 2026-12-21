"""Save the reference papers that can be saved, into Attachments/literature/ (not committed).

Run from the workspace's Code folder:
    cd Code && uv run python ../papers/0005-storyboard-for-conversers/Code/fetch_literature.py

Reads  literature-metadata.yaml (the collected sources).
Writes Attachments/literature/<id>.pdf and Attachments/literature/MANIFEST.tsv.

What it does:
  1. Copies PDFs the author already has (Downloads, Report/References) under the source's id.
  2. Downloads open copies: arXiv ids found in the metadata, plus a few direct open PDFs.
  3. Keeps a file only if it starts with %PDF, then checks the first page against the title in the metadata
     and records ok or MISMATCH. A mismatch means the metadata id or link may be wrong.
Nothing is overwritten, and paywalled papers are not attempted.
"""
import hashlib
import re
import shutil
import subprocess
import sys
import time
import urllib.request
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "Attachments" / "literature"
OUT.mkdir(parents=True, exist_ok=True)
META = yaml.safe_load((ROOT / "literature-metadata.yaml").read_text(encoding="utf-8"))["sources"]
BY_ID = {s["id"]: s for s in META}
HOME = Path.home()

# PDFs the author already has: (source path, id)
LOCAL = [
    (HOME / "Downloads" / "Segah.pdf", "peres2026"),
    (HOME / "Downloads" / "36921-2558-30018-1-10-20250915.pdf", "melodasilva2025"),
    (Path(r"K:\Himang\Akwaaba\References\How to Make chatbots productive – A user-oriented.pdf"), "janssen2022"),
    (Path(r"K:\Himang\Akwaaba\References\Why do Chatbots fail_ A Critical Success Factors Analysis.pdf"), "janssen2021"),
    (ROOT / "Literature" / "Wordalisation.pdf", "caut2025"),
]

# Direct open PDFs that are not on arXiv
DIRECT = {
    "silva2022": "https://www.scitepress.org/Papers/2022/108018/108018.pdf",
    "goncalves2024": "https://werpapers.dimap.ufrn.br/proceedings/WER2024/WER2024_paper_49.pdf",
    "ahire2025": "https://reyb.github.io/files/CUI_Health.pdf",
    "jurafsky2026a": "https://web.stanford.edu/~jurafsky/slp3/K.pdf",
    "jurafsky2026b": "https://web.stanford.edu/~jurafsky/slp3/26.pdf",
    "weizenbaum1966": "https://cse.buffalo.edu/~rapaport/572/S02/weizenbaum.eliza.1966.pdf",
    "patil2025": "https://raw.githubusercontent.com/mlresearch/v267/main/assets/patil25a/patil25a.pdf",
    "adamopoulou2020": "https://europepmc.org/backend/ptpmcrender.fcgi?accid=PMC7256567&blobtype=pdf",
    "laranjo2018": "https://europepmc.org/backend/ptpmcrender.fcgi?accid=PMC6118869&blobtype=pdf",
    "goddard2012": "https://europepmc.org/backend/ptpmcrender.fcgi?accid=PMC3240751&blobtype=pdf",
    "khan2024": "https://europepmc.org/backend/ptpmcrender.fcgi?accid=PMC10910659&blobtype=pdf",
}

ARXIV_PATTERNS = [
    r"arxiv\.org/(?:abs|pdf)/((?:[a-z\-]+/)?\d{4,7}(?:\.\d{4,5})?)",
    r"10\.48550/arXiv\.(\d{4}\.\d{4,5})",
    r"arXiv:(\d{4}\.\d{4,5})",
]
SKIP_ARXIV = {"stolcke2000"}  # old-style id, handled below only if it matches


def arxiv_id(entry):
    text = " ".join(str(entry.get(k, "")) for k in ("link", "venue", "access"))
    for pat in ARXIV_PATTERNS:
        m = re.search(pat, text)
        if m:
            return re.sub(r"v\d+$", "", m.group(1))
    return None


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def first_page(path):
    try:
        r = subprocess.run(["pdftotext", "-f", "1", "-l", "1", str(path), "-"], capture_output=True, timeout=60)
        return r.stdout.decode("utf-8", "ignore").lower()
    except Exception:
        return ""


def title_check(entry, path):
    text = first_page(path)
    if not text.strip():
        return "no-text"
    words = [w for w in re.findall(r"[a-z]{4,}", entry["title"].lower())]
    if not words:
        return "ok"
    hit = sum(1 for w in set(words) if w in text)
    return "ok" if hit / len(set(words)) >= 0.5 else "MISMATCH"


UA = "Mozilla/5.0 (compatible; VividLiteratureFetch/1.0)"


def fetch(url, dest):
    """Try urllib; if that fails (for example a certificate Python does not know), try curl, with verification on."""
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/pdf,*/*"})
        with urllib.request.urlopen(req, timeout=90) as r:
            data = r.read(80 * 1024 * 1024)
    except Exception as first:
        part = dest.with_suffix(".part")
        cmd = ["curl", "-L", "-sS", "--max-time", "120", "-A", UA, "-o", str(part), url]
        if "werpapers.dimap.ufrn.br" in url:
            # that host's certificate revocation server is offline; the certificate is still verified
            cmd.insert(1, "--ssl-no-revoke")
        res = subprocess.run(cmd, capture_output=True)
        if res.returncode != 0 or not part.exists():
            raise ValueError("%s; curl: %s" % (first, res.stderr.decode("utf-8", "ignore")[:80]))
        data = part.read_bytes()
        part.unlink()
    if not data.startswith(b"%PDF"):
        raise ValueError("not a PDF (starts with %r)" % data[:12])
    dest.write_bytes(data)


rows = []


def record(sid, status, path=None, source="", check=""):
    size = path.stat().st_size if path and path.exists() else 0
    digest = sha256(path) if size else ""
    rows.append((sid, path.name if size else "", size, digest, source, status, check, date.today().isoformat()))
    print(f"{sid:<18} {status:<10} {check:<9} {size:>9}  {source[:70]}")


# 1. local copies
for src, sid in LOCAL:
    dest = OUT / f"{sid}.pdf"
    if dest.exists():
        record(sid, "have", dest, "already saved", title_check(BY_ID[sid], dest))
    elif src.exists():
        shutil.copy2(src, dest)
        record(sid, "copied", dest, str(src), title_check(BY_ID[sid], dest))
    else:
        record(sid, "missing", None, str(src))

# 2. downloads
done = {r[0] for r in rows}
todo = []
for e in META:
    sid = e["id"]
    if sid in done:
        continue
    url = DIRECT.get(sid)
    if url is None:
        aid = arxiv_id(e)
        if aid:
            url = f"https://arxiv.org/pdf/{aid}"
    if url:
        todo.append((sid, url))

for n, (sid, url) in enumerate(todo):
    dest = OUT / f"{sid}.pdf"
    if dest.exists():
        record(sid, "have", dest, url, title_check(BY_ID[sid], dest))
        continue
    try:
        fetch(url, dest)
        record(sid, "downloaded", dest, url, title_check(BY_ID[sid], dest))
    except Exception as ex:  # keep going, record the reason
        record(sid, "FAILED", None, f"{url} ({str(ex)[:60]})")
    time.sleep(3)

# 3. everything else is not attempted
attempted = {r[0] for r in rows}
for e in META:
    if e["id"] not in attempted:
        rows.append((e["id"], "", 0, "", e.get("access", "")[:90], "not-attempted", "", date.today().isoformat()))

with open(OUT / "MANIFEST.tsv", "w", encoding="utf-8", newline="") as f:
    f.write("id\tfile\tbytes\tsha256\tsource\tstatus\ttitle_check\tdate\n")
    for r in rows:
        f.write("\t".join(str(x).replace("\t", " ") for x in r) + "\n")

ok = [r for r in rows if r[5] in ("downloaded", "copied", "have")]
print("\nsaved:", len(ok), "| failed:", sum(1 for r in rows if r[5] == "FAILED"),
      "| not attempted:", sum(1 for r in rows if r[5] == "not-attempted"),
      "| title mismatches:", sum(1 for r in ok if r[6] == "MISMATCH"))
