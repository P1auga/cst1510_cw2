# Task 11 - Push to GitHub

Commands run from the project root (the folder containing `main.py` and `requirements.txt`):

```bash
git init
git add .
git status                     # confirm no secrets, keys or database files are staged
git commit -m "Add weekly programming problem solutions and Streamlit portal"
git branch -M main
git remote add origin https://github.com/<user>/<repo>.git
git push -u origin main
```

Pre-push checks - each of these should print nothing:

```bash
git status --short
git ls-files | grep -iE "\.env$|secrets\.toml|\.db$|lab_users\.txt"
```

Verify the ignore rules actually bite before the first commit:

```bash
git check-ignore -v .env .streamlit/secrets.toml lab_week9.db
```

- `.env` and `.streamlit/secrets.toml` are ignored; only
  `.streamlit/secrets.toml.example` is committed.
- `*.db` is ignored, so `lab_week9.db` (which holds test credentials) never reaches GitHub.
- `lab_users.txt` holds password hashes, so it is ignored too - regenerate it by running
  `python "Week 09/extra_projects/W09T03_register_login.py"`.
- If a key was ever committed, rewriting the commit is not enough to revoke it - rotate the
  key at the provider.
