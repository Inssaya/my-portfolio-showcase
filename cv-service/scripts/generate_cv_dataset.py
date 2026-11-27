#!/usr/bin/env python3
"""Generate a synthetic CV dataset (PDF + JSON + JSONL) on CPU only.

    python scripts/generate_cv_dataset.py --out dataset            # all CVs
    python scripts/generate_cv_dataset.py --only 1 --out sample    # one example

Every CV is rendered with the service's own ReportLab builder
(app/cv/builder.py), so PDFs look exactly like what the product produces.
All people, employers, phones and e-mails are fictional.
"""
from __future__ import annotations

import argparse
import json
import os
import random
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from app.cv.builder import PICKABLE_STYLES, build_resume  # noqa: E402
from cvdata.data_ai import AI_THEMES  # noqa: E402

from cvdata.data_ai2 import AI_THEMES_2  # noqa: E402
from cvdata.data_cyber2 import CYBER_THEMES_2  # noqa: E402
from cvdata.data_finance2 import FINANCE_THEMES_2  # noqa: E402

try:  # added as the other domains are written
    from cvdata.data_cyber import CYBER_THEMES  # noqa: E402
except ImportError:
    CYBER_THEMES = []
try:
    from cvdata.data_finance import FINANCE_THEMES  # noqa: E402
except ImportError:
    FINANCE_THEMES = []

STYLES = (*PICKABLE_STYLES, "bold")

MALE = ["Yassir", "Omar", "Hamza", "Anas", "Mehdi", "Ayoub", "Karim", "Reda", "Ilyas", "Zakaria", "Adam", "Walid",
        "Soufiane", "Amine", "Tariq", "Hicham", "Bilal", "Nabil", "Othmane", "Rayan", "Lucas", "Mateo", "Daniel",
        "Samir", "Youssef",
        "Idriss", "Marouane", "Haitam", "Salim", "Fouad", "Abdelilah", "Mourad", "Jawad", "Yahya", "Taha", "Saad",
        "Elias", "Nicolas", "Hugo", "Rachid", "Brahim", "Said", "Moncef", "Anouar", "Ismail", "Zakariae", "Oussama",
        "Khalid", "Driss", "Noureddine"]
FEMALE = ["Salma", "Imane", "Nora", "Hajar", "Meryem", "Ghita", "Lina", "Sara", "Kenza", "Aya", "Rania", "Zineb",
          "Noura", "Yasmine", "Soukaina", "Hind", "Chaimae", "Lamia", "Maya", "Sofia", "Camille", "Inès",
          "Fatima-Zahra", "Dounia", "Amal",
          "Oumaima", "Btissam", "Khadija", "Asmae", "Wiam", "Ikram", "Siham", "Houda", "Majda", "Nada", "Rim", "Jihane",
          "Leila", "Manal", "Chaima", "Sanae", "Widad", "Laila", "Mouna", "Abir", "Nissrine", "Ibtissam", "Malak",
          "Selma", "Hasna"]
LAST = ["Benali", "El Idrissi", "Tazi", "Alaoui", "Berrada", "Chraibi", "Lahlou", "Fassi", "Bennani", "Ouazzani",
        "Skalli", "Amrani", "Zniber", "Kettani", "Mansouri", "Naciri", "Slaoui", "Benjelloun", "Haddad", "Cherkaoui",
        "El Fassi", "Rhazi", "Belkadi", "Sebti", "Guessous", "Tahiri", "Lamrani", "Bouzid", "Jabri", "Hajji",
        "Mernissi", "Filali", "Ziani", "Ghazali", "Daoudi", "Kabbaj", "Sqalli", "Boukhari", "El Mahdi", "Iraqi",
        "Moussaoui", "Rifai", "Karimi", "Lakhdar", "Bensouda", "Temsamani", "Azzouzi", "Oukhouya", "Merini", "Hamdaoui",
        "Belhaj", "Chafik", "Dahbi", "El Amrani", "El Khatib", "Fahmi", "Ghannam", "Hilali", "Idrissi Kaitouni", "Jebbari",
        "Kadiri", "Lazrak", "Maaroufi", "Nejjar", "Ouahbi", "Qadiri", "Raji", "Sahli", "Tounsi", "Wahbi",
        "Yacoubi", "Zaki", "Abouzaid", "Bakkali", "Charif", "Drissi", "El Ouafi", "Fennich", "Gharbi", "Hassani",
        "Ibrahimi", "Jouahri", "Kharbouch", "Lahrichi", "Marrakchi", "Nouri", "Ouled", "Sbihi", "Qorchi", "Rouissi",
        "Alami", "Bouabid", "Cherif", "Doukkali", "Ennaji", "Fikri", "Guerraoui", "Hamidi", "Imrani", "Janati"]
FIN_SCHOOLS = [("Master's in Finance", "ISCAE"), ("Master's in Financial Engineering", "Université Mohammed V"),
               ("Master's in Accounting, Audit & Finance", "ENCG"), ("Master's in Banking & Market Finance", "ENCG"),
               ("Master's in Applied Economics & Finance", "Université Hassan II"), ("Master's in Actuarial Science & Finance", "INSEA")]
CITIES = ["Casablanca", "Rabat", "Tangier", "Marrakech", "Fes", "Agadir", "Meknes", "Oujda", "Tetouan", "Kenitra"]
ABROAD = ["Paris", "Lyon", "Montreal", "Madrid", "Brussels", "Dubai"]
SCHOOLS = [("Engineering Degree, Computer Science", "EMSI"), ("Engineering Degree, Software Engineering", "ENSIAS"),
           ("Engineering Degree, Data Engineering", "INPT"), ("Master's in Data Science", "UM6P"),
           ("Engineering Degree, Computer Science & Networks", "EMSI"), ("Master's in Artificial Intelligence", "Université Hassan II"),
           ("Engineering Degree, Information Systems", "ENSA"), ("Master's in Applied Mathematics", "Université Mohammed V"),
           ("Engineering Degree, Telecommunications", "INPT"), ("Master's in Computer Science", "Université Cadi Ayyad")]
PREFIX = ["Atlas", "Nuvola", "Kasbah", "Orion", "Medina", "Tamsna", "Argan", "Zellige", "Sahara", "Rif", "Amal", "Noor",
          "Bayan", "Safi", "Lumen", "Vertex", "Cedar", "Kenzi", "Anfa", "Tinmel", "Ribat", "Dunes", "Oasis", "Souss"]
SUFFIX = {"ai": ["Data Labs", "AI Studio", "Analytics", "Intelligence", "Systems"], "health": ["Health Analytics", "MedTech", "Clinical Data"],
          "robot": ["Robotics", "Automation", "Mechatronics"], "data": ["Data Solutions", "Cloud Systems", "Insights"],
          "cyber": ["Security", "CyberDefense", "Secure Networks"], "fin": ["Capital", "Financial Services", "Advisory", "Asset Management"]}
LANG_SETS = [
    ["Arabic — Native", "French — C1", "English — B2"], ["Arabic — Native", "French — B2", "English — B2", "Spanish — A2"],
    ["Arabic — Native", "Tamazight — Native", "French — C1", "English — C1"], ["Arabic — Native", "French — C2", "English — B2", "German — A2"],
    ["French — Native", "Arabic — B2", "English — C1"], ["Arabic — Native", "English — C1", "French — B1"],
    ["Arabic — Native", "French — B2", "English — B1", "Italian — A2"], ["Arabic — Native", "French — C1", "English — C1", "Spanish — B1"],
]
OPENERS = {
    "student": ["Engineering student entering my final year, with a strong interest in {focus}.", "Final-year student building practical projects around {focus}.",
                "Engineering student specialising in {spec}, motivated by real-world work on {focus}."],
    "junior": ["Engineer with {yrs} year(s) of hands-on experience in {focus}.", "Early-career engineer delivering production work in {focus}.",
               "Graduate engineer who has shipped projects in {focus} since {grad}."],
    "mid": ["Engineer with {yrs}+ years of experience leading work on {focus}.", "Experienced practitioner focused on {focus}, comfortable owning projects end to end.",
            "Senior-leaning engineer with {yrs} years in {focus}, mentoring juniors and partnering with business teams."],
}
GOALS = {
    "student": "I am seeking a 6-month final-year internship (PFE) starting {pfe}, with the opportunity to transition into a full-time role after graduation.",
    "junior": "I am looking for a role where I can deepen my expertise and take on more ownership.",
    "mid": "I am looking for a senior role with technical leadership and measurable impact.",
}


def fill(text: str, rng: random.Random) -> str:
    rules = {"[p]": lambda: str(rng.randint(81, 97)), "[n]": lambda: str(rng.randint(3, 24)), "[k]": lambda: str(rng.randint(8, 95)),
             "[m]": lambda: str(rng.choice([45, 80, 120, 180, 250, 320, 450, 600])), "[x]": lambda: str(rng.randint(2, 6))}
    for token, fn in rules.items():
        while token in text:
            text = text.replace(token, fn(), 1)
    return text


def flatten(themes: list[dict], domain: str) -> list[dict]:
    people = []
    for theme in themes:
        count = len(theme["patterns"][0][3])
        for slot in range(count):
            people.append({"domain": domain, "theme": theme, "slot": slot})
    return people


def build_people(batch: int = 1) -> list[dict]:
    if batch == 1:
        return flatten(AI_THEMES, "ai") + flatten(CYBER_THEMES, "cyber") + flatten(FINANCE_THEMES, "finance")
    return flatten(AI_THEMES_2, "ai") + flatten(CYBER_THEMES_2, "cyber") + flatten(FINANCE_THEMES_2, "finance")


def make_cv(idx: int, person: dict, seed: int) -> dict:
    rng = random.Random(seed * 1000 + idx)
    theme, slot, domain = person["theme"], person["slot"], person["domain"]
    gender = "female" if idx % 2 == 0 else "male"
    first = (FEMALE if gender == "female" else MALE)[(idx - 1) // 2]
    last = LAST[idx - 1]
    name = f"{first} {last}"
    handle = re.sub(r"[^a-z]", "", (first + last).lower())
    city = rng.choice(CITIES if rng.random() < 0.85 else ABROAD)
    country = "Morocco" if city in CITIES else {"Paris": "France", "Lyon": "France", "Montreal": "Canada", "Madrid": "Spain",
                                                "Brussels": "Belgium", "Dubai": "UAE"}[city]
    phone = f"+212 6 {rng.randint(10, 99)} {rng.randint(10, 99)} {rng.randint(10, 99)} {rng.randint(10, 99)}" if country == "Morocco" else \
        f"+33 6 {rng.randint(10, 99)} {rng.randint(10, 99)} {rng.randint(10, 99)} {rng.randint(10, 99)}"
    contact = "\n".join([f"{city}, {country}", phone, f"{handle}@example.com", f"github.com/{handle}-dev", f"{handle}.example.dev"])

    level = ["student", "junior", "mid"][(idx - 1) % 3] if idx % 7 else "student"
    degree, school = (FIN_SCHOOLS if domain == "finance" else SCHOOLS)[rng.randrange(6 if domain == "finance" else len(SCHOOLS))]
    if "spec" in theme:
        spec = theme["spec"]
    elif theme in AI_THEMES:
        spec = theme["headline"].split(" & ")[0]  # batch 1 wording, kept as is
    else:
        spec = re.sub(r" (Engineer|Scientist|Data Scientist)$", "", theme["headline"])
    grad = {"student": 2027, "junior": rng.choice([2024, 2025]), "mid": rng.choice([2019, 2020, 2021])}[level]
    yrs = {"student": 0, "junior": 2026 - grad, "mid": 2026 - grad}[level]
    focus = theme["focus"]

    def employer(kind: str) -> str:
        return f"{rng.choice(PREFIX)} {rng.choice(SUFFIX.get(kind, SUFFIX['ai']))}"

    # ---- projects (slot-unique) ----
    projects = []
    for name_fmt, desc_fmt, stack, slots in theme["patterns"]:
        vals = slots[slot % len(slots)]
        title = name_fmt.format(*vals)
        desc = fill(desc_fmt.format(*vals), rng)
        projects.append(f"{title} — {desc} {stack}.")

    # ---- experience ----
    exps = theme["exps"]
    primary, secondary = exps[slot % len(exps)], exps[(slot + len(exps) // 2) % len(exps)]

    def entry(tpl, start, end, kind):
        title, ekind, bullets = tpl
        lines = [f"{title} | {employer(ekind if ekind in SUFFIX else kind)} | {start} – {end} | {city}, {country}"]
        lines += [f"- {fill(b, rng)}" for b in bullets]
        return "\n".join(lines)

    experience = internships = ""
    if level == "student":
        internships = entry(primary, "Jun 2026", "Present", domain)
        internships += "\n" + entry(secondary, "Jul 2025", "Aug 2025 · 2 months", domain)
        pfe = "February 2027"
    elif level == "junior":
        experience = entry(primary, f"Mar {grad + 1}", "Present", domain)
        internships = entry(secondary, f"Jun {grad - 1}", f"Aug {grad - 1} · 3 months", domain)
        pfe = ""
    else:
        experience = entry(primary, f"Jan {grad + 3}", "Present", domain) + "\n" + entry(secondary, f"Sep {grad}", f"Dec {grad + 2}", domain)
        pfe = ""

    education = f"{degree} | {school}, {city if country == 'Morocco' else 'Casablanca'} | {grad - 5} – {grad}\nSpecialization: {spec}"
    if level != "student":
        education += f"\nGraduated with honours · thesis on {focus.split(',')[0]}"

    certs = theme["certs"][slot * 3: slot * 3 + 3]
    certifications = "\n".join(f"{c} — {issuer}" for c, issuer in certs)
    skills = "\n".join(f"{label}: {items}" for label, items in theme["skills"])
    langs = "\n".join(rng.choice(LANG_SETS))
    profile = f"{rng.choice(OPENERS[level]).format(focus=focus, spec=spec, yrs=max(yrs, 1), grad=grad)} {GOALS[level].format(pfe=pfe)}"
    if domain == "finance":
        for a, b in (("Engineering student", "Finance student"), ("Engineer", "Professional"), ("engineer", "professional"),
                     ("technical leadership", "team leadership")):
            profile = profile.replace(a, b)
    headline = theme["headline"]
    style = STYLES[(idx - 1) % len(STYLES)]

    return dict(id=f"cv_{idx:03d}", domain=domain, theme=theme["key"], gender=gender, level=level, style=style,
                full_name=name, headline=headline, contact=contact, profile=profile, experience=experience,
                internships=internships, education=education, skills=skills, languages=langs,
                interests="\n".join(theme["interests"]), projects="\n".join(projects), certifications=certifications)


FIELDS = ("full_name", "contact", "headline", "profile", "experience", "internships", "education", "skills",
          "languages", "interests", "projects", "certifications")


def render(args: tuple[dict, str, bool]) -> dict:
    cv, out, pdf = args
    text = "\n\n".join(f"{k.upper()}\n{cv[k]}" for k in FIELDS if cv[k])
    rec = {**cv, "text": text}
    if pdf:
        data, pages = build_resume(style=cv["style"], **{k: cv[k] for k in FIELDS})
        path = Path(out) / f"{cv['id']}_{cv['domain']}_{cv['theme']}.pdf"
        path.write_bytes(data)
        rec.update(pdf=str(path.relative_to(out)), pages=pages)
    return rec


def validate(cvs: list[dict]) -> None:
    def uniq(label, values):
        dup = {v for v in values if values.count(v) > 1}
        assert not dup, f"duplicate {label}: {sorted(dup)[:3]}"
    uniq("names", [c["full_name"] for c in cvs])
    uniq("emails", [c["contact"].splitlines()[2] for c in cvs])
    uniq("projects", [p.split(" — ")[0] for c in cvs for p in c["projects"].splitlines()])
    uniq("certificates", [x.split(" — ")[0] for c in cvs for x in c["certifications"].splitlines()])
    uniq("experience entries", [l for c in cvs for k in ("experience", "internships") for l in c[k].splitlines() if l.startswith("- ")])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="dataset")
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--batch", type=int, default=1, choices=(1, 2), help="1 = first 50 CVs, 2 = 50 different ones")
    ap.add_argument("--only", type=int, nargs="*", help="build only these 1-based CV numbers")
    ap.add_argument("--no-pdf", action="store_true")
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 1)
    a = ap.parse_args()

    first = build_people(1)
    cvs = [make_cv(i, p, a.seed) for i, p in enumerate(first, 1)]
    if a.batch == 2:
        cvs += [make_cv(i, p, a.seed) for i, p in enumerate(build_people(2), len(first) + 1)]
    if not a.only:
        validate(cvs)  # uniqueness is checked across every batch generated
    if a.batch == 2:
        cvs = [c for c in cvs if int(c["id"][3:]) > len(first)]
    if a.only:
        cvs = [c for c in cvs if int(c["id"][3:]) in a.only]
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    jobs = [(c, str(out), not a.no_pdf) for c in cvs]
    with ProcessPoolExecutor(a.workers) as pool:
        recs = list(pool.map(render, jobs))
    with open(out / "cvs.jsonl", "w", encoding="utf-8") as f:
        for r in recs:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"{len(recs)} CVs -> {out} ({sum(r.get('pages', 0) for r in recs)} pages)")


if __name__ == "__main__":
    main()
