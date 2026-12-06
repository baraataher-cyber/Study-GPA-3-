#!/usr/bin/env python3
"""Generate simple per-lecture study pages for the Study Hub.

Usage: python3 gen.py content/<subject>.json

Each content file is a list of lecture objects:
{
  "subject": "discrete", "subject_en": "Discrete Structure", "subject_ar": "الرياضيات المنفصلة",
  "lectures": [
    {"file": "files/discrete/chapter1.html", "chip": "Summary",
     "title": "Chapter 1: Logic and Proofs", "sub": "الفصل الأول",
     "pdf": "files/discrete/chapter1.pdf",
     "one_en": "...", "one_ar": "...",
     "points": [{"t": "...", "en": "...", "ar": "..."}],
     "example": {"q": "...", "a": "..."},
     "check": ["...", "..."]
    }
  ]
}
It writes the HTML and adds/updates the lecture's chip in manifest.json.
"""
import json, os, sys, html

ROOT = os.path.dirname(os.path.abspath(__file__))

CSS = """
:root{--bg:#0a0f1e;--card:#131c38;--line:#24335f;--txt:#e8eefc;--dim:#9fb0d8;--accent:#4f8cff;--gold:#fbbf24;--goldbg:#2a2110}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
body{margin:0;background:var(--bg);color:var(--txt);font-family:"Segoe UI",system-ui,-apple-system,Roboto,"Helvetica Neue",Arial,sans-serif;line-height:1.6;padding:env(safe-area-inset-top) 0 env(safe-area-inset-bottom)}
.wrap{max-width:720px;margin:0 auto;padding:18px 16px 64px}
a{color:var(--accent)}
.back{display:inline-block;text-decoration:none;color:var(--dim);font-size:.9rem;padding:6px 0}
.sub{color:var(--dim);font-size:.85rem;margin:10px 0 0}
h1{font-size:1.45rem;margin:4px 0 0;line-height:1.3}
h1 small{display:block;font-size:.95rem;color:var(--dim);font-weight:400;margin-top:4px}
.star{background:var(--goldbg);border:1px solid var(--gold);border-radius:16px;padding:16px;margin:20px 0 8px;box-shadow:0 0 0 4px rgba(251,191,36,.06)}
.tag{display:inline-block;font-size:.75rem;font-weight:700;letter-spacing:.04em;color:#0a0f1e;background:var(--gold);border-radius:999px;padding:3px 10px}
.star .en{font-size:1.08rem;font-weight:600;margin:12px 0 0;color:#fff8e6}
.ar{direction:rtl;text-align:right;font-family:"Segoe UI",Tahoma,Arial,sans-serif;color:var(--dim);margin:6px 0 0}
.star .ar{color:#f3e2b6;font-size:1rem}
h2{font-size:.82rem;text-transform:uppercase;letter-spacing:.08em;color:var(--dim);margin:28px 0 8px}
ol.pts{list-style:none;counter-reset:p;padding:0;margin:0}
ol.pts li{counter-increment:p;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px 14px 14px 46px;margin:10px 0;position:relative}
ol.pts li::before{content:counter(p);position:absolute;left:14px;top:14px;width:22px;height:22px;border-radius:50%;background:var(--accent);color:#fff;font-size:.78rem;font-weight:700;display:flex;align-items:center;justify-content:center}
ol.pts b{display:block;font-size:1rem;margin-bottom:2px}
ol.pts .en{margin:0;font-size:.95rem}
ol.pts .ar{font-size:.92rem;margin-top:4px}
.ex{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px;margin:10px 0}
.ex p{margin:6px 0 0;font-size:.95rem}
.ex .q{color:var(--dim);font-size:.85rem;margin:0}
.ex .a{direction:ltr;text-align:left;font-family:ui-monospace,Consolas,monospace;background:#0e1730;border-radius:10px;padding:10px 12px;margin-top:10px;white-space:pre-wrap;font-size:.92rem}
ul.chk{padding:0;margin:0;list-style:none}
ul.chk li{padding:8px 0 8px 26px;position:relative;border-bottom:1px solid #1b2850;font-size:.95rem}
ul.chk li:last-child{border-bottom:0}
ul.chk li::before{content:"☐";position:absolute;left:2px;top:7px;color:var(--accent)}
footer{margin-top:34px;display:flex;flex-wrap:wrap;gap:10px}
footer a{display:inline-flex;align-items:center;min-height:44px;padding:0 16px;border-radius:12px;text-decoration:none;font-size:.92rem;border:1px solid var(--line)}
footer a.pdf{background:var(--accent);border-color:var(--accent);color:#fff}
footer a.hub{background:#1d2b57;color:var(--txt)}
"""

TPL = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex,nofollow">
<meta name="theme-color" content="#0a0f1e">
<title>{title} · Study Hub</title>
<style>{css}</style>
</head>
<body>
<div class="wrap">
<a class="back" href="../../index.html">← Study Hub</a>
<p class="sub">{subject_en} · {subject_ar}</p>
<h1>{title}<small>{sub}</small></h1>
<section class="star">
<span class="tag">أهم حاجة في المحاضرة · the one thing</span>
<p class="en">{one_en}</p>
<p class="ar">{one_ar}</p>
</section>
<h2>أهم النقاط · key points</h2>
<ol class="pts">
{points}
</ol>
{example}
<h2>قبل الامتحان · before the exam</h2>
<ul class="chk">
{check}
</ul>
<footer>
<a class="pdf" href="{pdfrel}">محاضرة PDF</a>
<a class="hub" href="../../index.html">كل المواد</a>
</footer>
</div>
</body>
</html>
"""


def e(s):
    return html.escape(s, quote=True)


def rel(path):
    # from files/<subj>/x.html up to root
    return "../../" + path


def build(lec, meta):
    pts = "\n".join(
        f'<li><b>{e(p["t"])}</b><p class="en">{e(p["en"])}</p><p class="ar">{e(p["ar"])}</p></li>'
        for p in lec["points"]
    )
    ex = ""
    if lec.get("example"):
        ex = (
            '<h2>مثال سريع · quick example</h2>\n<div class="ex">'
            f'<p class="q">{e(lec["example"]["q"])}</p>'
            f'<p class="a">{e(lec["example"]["a"])}</p></div>'
        )
    chk = "\n".join(f'<li>{e(c)}</li>' for c in lec.get("check", []))
    out = TPL.format(
        css=CSS,
        title=e(lec["title"]),
        sub=e(lec.get("sub", "")),
        subject_en=e(meta["subject_en"]),
        subject_ar=e(meta["subject_ar"]),
        one_en=e(lec["one_en"]),
        one_ar=e(lec["one_ar"]),
        points=pts,
        example=ex,
        check=chk,
        pdfrel=rel(lec["pdf"]),
    )
    dest = os.path.join(ROOT, lec["file"])
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8") as f:
        f.write(out)
    return lec["file"]


def patch_manifest(meta, written):
    mpath = os.path.join(ROOT, "manifest.json")
    m = json.load(open(mpath, encoding="utf-8"))
    subj = next(s for s in m["subjects"] if s["id"] == meta["subject"])
    by_file = {}
    for lec in meta["lectures"]:
        by_file[lec["file"]] = lec
    added = []
    for lec in subj["lectures"]:
        # match lecture by its pdf path (stable) or by index
        match = None
        for cand in meta["lectures"]:
            if cand.get("pdf") and cand["pdf"] in [p["url"] for p in lec.get("pdf", [])]:
                match = cand
                break
        if match is None:
            for cand in meta["lectures"]:
                if str(cand.get("n")) == str(lec["n"]):
                    match = cand
                    break
        if match is None:
            continue
        chip = {"label": match.get("chip", "Summary"), "url": match["file"]}
        existing = [h for h in lec.get("html", []) if h["url"] != chip["url"]]
        lec["html"] = [chip] + existing
        added.append((subj["id"], lec["title"], chip["url"]))
    m["updated"] = "2026-12-06"
    with open(mpath, "w", encoding="utf-8") as f:
        json.dump(m, f, ensure_ascii=False, indent=1)
    return added


def main():
    meta = json.load(open(sys.argv[1], encoding="utf-8"))
    for lec in meta["lectures"]:
        build(lec, meta)
    added = patch_manifest(meta, None)
    for a in added:
        print("chip:", a)
    print("wrote", len(meta["lectures"]), "pages")


if __name__ == "__main__":
    main()
