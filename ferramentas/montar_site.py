"""Monta site/publicar/ a partir de site/modelo.html, catalogo.json e INSTALAR.md."""
import json, os, shutil
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = 'https://github.com/guilhermejan/arsenal-skills'
c = json.load(open(os.path.join(R, 'catalogo.json'), encoding='utf-8'))
modelo = open(os.path.join(R, 'site', 'modelo.html'), encoding='utf-8').read()
out = os.path.join(R, 'site', 'publicar'); os.makedirs(out, exist_ok=True)

oc = json.load(open(os.path.join(R, 'ocasioes.json'), encoding='utf-8'))
def ocas(lang, serve):
    m = {x['nome']: x for x in c}
    return [dict(id=o['id'], nome=o[lang][0], quem=o[lang][1], custo=o['custo'][0 if lang=='pt' else 1], melhor=[[n, m[n][serve]] for n in o['melhor']], barato=o['barato']) for o in oc]

def pagina(html, dados, lang='pt'):
    html = html.replace('__OCAS__', json.dumps(ocas(lang, 'serve' if lang=='pt' else 'serve_en'), ensure_ascii=False).replace('</', '<\\/'))
    return html.replace('__DATA__', json.dumps(dados, ensure_ascii=False).replace('</', '<\\/')).replace('__REPO__', REPO).replace('__N__', str(len(dados)))

# Português (o modelo já está em português)
pt = pagina(modelo, c)

# Inglês: troca os textos do modelo e traduz categoria/descrições do catálogo
tr = json.load(open(os.path.join(R, 'ferramentas', 'traducoes_en.json'), encoding='utf-8'))
en_html = modelo
for a, b in json.load(open(os.path.join(R, 'site', 'textos_en.json'), encoding='utf-8')):
    assert a in en_html, 'texto não encontrado no modelo: ' + a[:60]
    en_html = en_html.replace(a, b)
c_en = []
for x in c:
    y = dict(x)
    y['categoria'] = tr['categorias'].get(x['categoria'], x['categoria'])
    y['por_que'] = tr['por_que'].get(x['nome'], '') if x.get('por_que') else ''
    y['descricao'] = tr['descricao'].get(x['nome'], x['descricao'])
    y['serve'] = x['serve_en']
    c_en.append(y)
faltam = [x['nome'] for x in c if x.get('por_que') and x['nome'] not in tr['por_que']]
assert not faltam, 'falta tradução de por_que: ' + ', '.join(faltam)
en = pagina(en_html, c_en, 'en')

# / = inglês por padrão; a Vercel manda para /pt/ quem tem o navegador em português
# Na Vercel, arquivo estático vence rewrite: por isso não há index.html na raiz; a raiz é um rewrite.
if os.path.exists(os.path.join(out, 'index.html')): os.remove(os.path.join(out, 'index.html'))
for pasta, html in (('en', en), ('pt', pt)):
    d = os.path.join(out, pasta); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(html)
shutil.copy(os.path.join(R, 'catalogo.json'), out)
shutil.copy(os.path.join(R, 'INSTALAR.md'), os.path.join(out, 'instalar.md'))
shutil.copy(os.path.join(R, 'CEREBRO.md'), os.path.join(out, 'cerebro.md'))
shutil.copy(os.path.join(R, 'OCASIOES.md'), os.path.join(out, 'ocasioes.md'))
shutil.copy(os.path.join(R, 'OCCASIONS.md'), os.path.join(out, 'occasions.md'))
open(os.path.join(out,'llms.txt'),'w',encoding='utf-8').write('# Arsenal Skills\n\n> The most useful skills for Claude Code and Codex, beginner or not. If the person pasted this site, they want to install: confirm with them and follow the script (written in Portuguese; always talk to the person in their own language).\n\n- [Install script for Claude](https://claudestartshere.vercel.app/instalar.md)\n- [Brain guide (Obsidian + Graphify), PT](https://claudestartshere.vercel.app/cerebro.md)\n- [Skill catalog](https://claudestartshere.vercel.app/catalogo.json)\n- [Repository]('+REPO+')\n')
json.dump({
    "rewrites": [{"source": "/", "has": [{"type": "header", "key": "accept-language", "value": "(?i)^pt.*"}], "destination": "/pt/index.html"},
                 {"source": "/", "destination": "/en/index.html"}],
    "headers": [
        {"source": "/(.*)\\.(md|txt)", "headers": [{"key": "Content-Type", "value": "text/markdown; charset=utf-8"}]},
        {"source": "/", "headers": [{"key": "Vary", "value": "Accept-Language"}]}
    ]}, open(os.path.join(out, 'vercel.json'), 'w'), indent=1)
print('site/publicar pronto:', len(c), 'skills')
