# Synthetic CV dataset: 100 CVs (60 AI, 20 cybersecurity, 20 finance)

All people, e-mails (@example.com), phones and employers are FICTIONAL test data.

- `*.pdf` named `<domain>-<speciality>__<first-last>__<email>__<phone>.pdf`
- `accounts.csv`: one row per CV with what is needed to register a test candidate (name, e-mail, phone, location, job title, speciality, level)
- `cvs.jsonl`: full structured fields + plain text per CV (for training / checking results)

Note: @example.com cannot receive mail. If the app requires e-mail verification, replace the e-mail column with plus-addresses of a real test inbox.
Regenerate: `python cv-service/scripts/generate_cv_dataset.py --batch 1|2 --out <dir>` then `python cv-service/scripts/finalize_dataset.py <dir1> <dir2> cv-dataset`
