# Synthetic CV dataset, batch 2 (50 different CVs, cv_051 to cv_100)

- 30 AI/Data Science (10 new sub-fields), 10 Cybersecurity, 10 Finance; 25 female / 25 male
- new people, specialities, projects, certificates and experience, checked for duplicates against batch 1 too
- `cvs.jsonl`: structured fields + plain `text` per CV; all people, employers, phones and e-mails are fictional

Regenerate: `python cv-service/scripts/generate_cv_dataset.py --batch 2 --out cv-dataset-2`
