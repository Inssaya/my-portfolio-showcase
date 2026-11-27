# Synthetic CV dataset (50 CVs)

- 30 AI/Data Science, 10 Cybersecurity, 10 Finance; 25 female / 25 male
- levels: student (PFE seekers), junior, mid; 9 visual styles
- every CV has its own projects, certificates and experience entries (checked for duplicates)
- `cvs.jsonl`: one record per CV with all structured fields + plain `text` (training data)
- all people, employers, phones and e-mails are fictional

Regenerate on CPU: `python cv-service/scripts/generate_cv_dataset.py --out cv-dataset`
