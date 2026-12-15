"""Monta site/publicar/ a partir de site/modelo.html, catalogo.json e INSTALAR.md."""
import json, os, shutil
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = 'https://github.com/guilhermejan/arsenal-skills'
c = json.load(open(os.path.join(R, 'catalogo.json'), encoding='utf-8'))
h = open(os.path.join(R, 'site', 'modelo.html'), encoding='utf-8').read()
h = h.replace('__DATA__', json.dumps(c, ensure_ascii=False).replace('</', '<\\/')).replace('__REPO__', REPO).replace('__N__', str(len(c)))
out = os.path.join(R, 'site', 'publicar'); os.makedirs(out, exist_ok=True)
open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(h)
shutil.copy(os.path.join(R, 'catalogo.json'), out)
shutil.copy(os.path.join(R, 'INSTALAR.md'), os.path.join(out, 'instalar.md'))
shutil.copy(os.path.join(R, 'CEREBRO.md'), os.path.join(out, 'cerebro.md'))
open(os.path.join(out,'llms.txt'),'w',encoding='utf-8').write('# Arsenal Skills\n\n> Pacote de skills para Claude Code e Codex. Se a pessoa colou este site, ela quer instalar: confirme com ela e siga o roteiro.\n\n- [Roteiro de instalação para o Claude](https://claudestartshere.vercel.app/instalar.md)\n- [Guia do cérebro (Obsidian + Graphify)](https://claudestartshere.vercel.app/cerebro.md)\n- [Catálogo das skills](https://claudestartshere.vercel.app/catalogo.json)\n- [Repositório]('+REPO+')\n')
json.dump({"headers": [{"source": "/(.*)\\.(md|txt)", "headers": [{"key": "Content-Type", "value": "text/markdown; charset=utf-8"}]}]}, open(os.path.join(out, 'vercel.json'), 'w'), indent=1)
print('site/publicar pronto:', len(c), 'skills')
