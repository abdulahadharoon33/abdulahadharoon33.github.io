# Portfolio Pro — publish and maintain

1. Extract the ZIP. Open `site/index.html` to preview. Search, filters, theme and details work offline.
2. Review the project claims, dates, contact links and all public code. Django dates are not supplied. Check the committed SQLite files in the two Django repos and remove any credentials/private data from public history before highlighting them.
3. On GitHub create a public repository named `abdulahadharoon33.github.io` with no initial README (if it already exists, clone it and review/merge instead of overwriting). Upload `site`, `scripts`, `.github` and this README/instructions from the extracted package, keeping their folder structure. GitHub web upload may omit dot-folders; prefer Git CLI.
4. In that website repository: Settings → Pages → Source → GitHub Actions. If needed, Actions → Build and refresh portfolio → Run workflow. The URL will be https://abdulahadharoon33.github.io/ after successful deployment.
5. For the GitHub profile, create a separate public repository named `abdulahadharoon33` and upload `profile/README.md` as its root README.md. If it exists, edit after reviewing current content. Do not upload the profile README into a project repo.
6. Add website and headline to LinkedIn (see LinkedIn.txt).

## How it refreshes

The workflow runs on pushes to main, a daily UTC schedule, or manual dispatch. It obtains public repository metadata from GitHub, runs JS syntax checks and deploys the site to Pages without changing any project repo or its history. It uses the built-in Actions token only in the runner; no token is sent to the website. Scheduled jobs can be delayed or disabled after inactivity by GitHub. A failed sync stops that deployment, leaving the previously deployed site intact.

To automatically feature a future repository: publish only approved code, set a meaningful description, and add the topic `portfolio` plus one of `ai`, `django`, `full-stack`, `integration`, `odoo`. Run the workflow manually or wait for its scheduled run. Without `portfolio`, no new uncurated project will appear. The 13 explicitly listed projects remain curated and do not need the topic. An uncategorized opt-in repository appears under All. Do not use the topic for sensitive or unfinished work.

For a richer manually curated case study, edit `site/catalog.js` and add screenshots with permission, your actual role, documented architecture, validation results and verified impact. Dates remain separate from GitHub push dates. New cases have no invented dates. Never insert a secret into these public files.

## Local validation

Use `node --check site/app.js`, `node --check site/catalog.js`, `python -m py_compile scripts/sync.py`. For a local server: `python -m http.server 8000 --directory site` and open http://localhost:8000. GitHub Actions publishing requires actual account access and has not been performed by the package author.
