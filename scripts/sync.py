"""Cache public GitHub metadata for the static site; never publish private repos."""
import datetime as dt
import json
import os
from pathlib import Path
import urllib.request

OWNER = 'abdulahadharoon33'
ROOT = Path(__file__).resolve().parents[1]
headers = {'Accept': 'application/vnd.github+json', 'User-Agent': 'portfolio-sync'}
if os.getenv('GH_TOKEN'):
    headers['Authorization'] = 'Bearer ' + os.environ['GH_TOKEN']
repos = {}
page = 1
while True:
    url = f'https://api.github.com/users/{OWNER}/repos?type=owner&per_page=100&page={page}'
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as response:
        rows = json.load(response)
    for r in rows:
        if r.get('private') or r.get('fork') or r.get('archived') or r.get('owner', {}).get('login') != OWNER:
            continue
        topics = set(r.get('topics', []))
        category = next((c for t,c in [('ai','AI'),('django','Django'),('full-stack','Full-stack'),('integration','Integrations'),('odoo','ERP')] if t in topics), 'Other')
        repos[r['name']] = {'description': r.get('description'), 'language': r.get('language'), 'pushedAt': r.get('pushed_at'), 'stars': r.get('stargazers_count'), 'forks': r.get('forks_count'), 'optIn': 'portfolio' in topics, 'category': category}
    if len(rows) < 100:
        break
    page += 1
out = {'repos': repos, 'synced': dt.datetime.now(dt.timezone.utc).isoformat()}
(ROOT/'site'/'github-data.js').write_text('window.GITHUB_DATA = '+json.dumps(out, ensure_ascii=True)+';\n', encoding='utf-8')
print(f'Fetched {len(repos)} public repositories.')
