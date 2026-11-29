#!/usr/bin/env python3
"""Merge cv-dataset (batch 1) + cv-dataset-2 (batch 2) into ONE folder and give every
PDF a self-describing name:  <domain>-<speciality>__<first-last>__<email>__<phone>.pdf
Also writes accounts.csv (fields needed to register a test candidate account).
Usage: python cv-service/scripts/finalize_dataset.py cv-dataset cv-dataset-2 merged
"""
import csv, json, re, shutil, sys, unicodedata
from pathlib import Path

def slug(t):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")

*srcs, dst = map(Path, sys.argv[1:])
dst.mkdir(parents=True, exist_ok=True)
rows, recs = [], []
for src in srcs:
    for line in open(src / "cvs.jsonl", encoding="utf-8"):
        r = json.loads(line)
        city_country, phone, email, github, site = r["contact"].splitlines()
        first, _, last = r["full_name"].partition(" ")
        spec = f"{r['domain']}-{r['theme']}"
        name = f"{spec}__{slug(r['full_name'])}__{email}__{re.sub(r'[^0-9]', '', phone)}.pdf"
        shutil.copy2(src / r["pdf"], dst / name)
        r["pdf"] = name
        recs.append(r)
        rows.append(dict(cv_id=r["id"], file=name, full_name=r["full_name"], first_name=first, last_name=last,
                         gender=r["gender"], email=email, phone=phone, location=city_country, job_title=r["headline"],
                         speciality=spec, level=r["level"], github=github, website=site))
recs.sort(key=lambda r: r["id"]); rows.sort(key=lambda r: r["cv_id"])
with open(dst / "cvs.jsonl", "w", encoding="utf-8") as f:
    f.writelines(json.dumps(r, ensure_ascii=False) + "\n" for r in recs)
with open(dst / "accounts.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(len(recs), "CVs ->", dst)
