"""Busca no GitHub as estrelas do repositório de origem de cada skill e grava ferramentas/estrelas.json.
Rode de vez em quando para atualizar: python ferramentas/buscar_estrelas.py
Usa o `gh` (GitHub CLI) já logado; só lê dados públicos."""
import json, os, re, subprocess, datetime, shutil
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GH = shutil.which('gh') or r'C:\Program Files\GitHub CLI\gh.exe'
c = json.load(open(os.path.join(R, 'catalogo.json'), encoding='utf-8'))
PROPRIO = 'guilhermejan/arsenal-skills'

def repo_de(x):
    """owner/repo de onde a skill vem; skills próprias moram no repositório do Arsenal."""
    if x['tipo'] == 'proprio': return PROPRIO
    m = re.match(r'^([\w.-]+/[\w.-]+)$', x['origem'])
    return m.group(1) if m else None

repos = sorted({r for r in map(repo_de, c) if r})
out = {'data': datetime.date.today().isoformat(), 'repos': {}}
for r in repos:
    p = subprocess.run([GH, 'api', f'repos/{r}', '--jq', '.stargazers_count'], capture_output=True, text=True)
    if p.returncode == 0 and p.stdout.strip().isdigit():
        out['repos'][r] = int(p.stdout.strip())
    else:
        print('sem dado:', r, p.stderr.strip()[:80])
json.dump(out, open(os.path.join(R, 'ferramentas', 'estrelas.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(out['repos']), 'repositórios,', out['data'])
