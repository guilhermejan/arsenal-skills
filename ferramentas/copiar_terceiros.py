"""Copia para skills/terceiros/ as skills de terceiros com licença livre (MIT, Apache-2.0, CC-BY, CC-BY-SA),
a partir das cópias instaladas localmente, sem arquivos de uso pessoal. Atualiza catalogo.json com o campo 'no_repo'."""
import json, os, shutil, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOME = os.path.expanduser('~')
LIVRES = {'BehiSecc/VibeSec-Skill':'Apache-2.0','HKUDS/CLI-Anything':'Apache-2.0','Leonxlnx/taste-skill':'MIT','NVIDIA/SkillSpector':'Apache-2.0',
 'Upload-Post/upload-post-skills':'MIT','affaan-m/ECC':'MIT','artemnovitckii/claude-animation-skills':'MIT','bradautomates/claude-video':'MIT',
 'cloudflare/skills':'Apache-2.0','emilkowalski/skills':'MIT','google/skills':'Apache-2.0','gosom/google-maps-scraper':'MIT',
 'heygen-com/hyperframes':'Apache-2.0','latent-spaces/brag':'MIT','mackswendhell/humanizer-pt-br':'MIT','obra/superpowers':'MIT',
 'pbakaus/impeccable':'Apache-2.0','sergebulaev/instagram-skills':'MIT','trailofbits/skills':'CC-BY-SA-4.0','usestrix/strix':'Apache-2.0',
 'vercel-labs/skills':'MIT','Graphify-Labs/graphify':'Apache-2.0'}
FORA = {'.codex-marketplace','skills','USO-LOCAL.md','ORIGEM-LOCAL.json','.git','__pycache__','node_modules','.venv','venv','.DS_Store'}
ign = lambda d, names: [n for n in names if n in FORA or n.endswith('.pyc') or n.startswith('USO-LOCAL')]
UP = sys.argv[1] if len(sys.argv) > 1 else None  # pasta com os repositórios oficiais clonados (dono__repo)
import re
_idx = {}
def achar_na_fonte(origem, nome):
    if not UP: return None
    base = os.path.join(UP, origem.replace('/','__'))
    if base not in _idx:
        m = {}
        for root, dirs, files in os.walk(base):
            dirs[:] = [d for d in dirs if d not in ('.git','node_modules')]
            if 'SKILL.md' in files:
                t = open(os.path.join(root,'SKILL.md'),encoding='utf-8',errors='ignore').read(3000)
                n = re.search(r'^name:\s*["\']?([\w.-]+)', t, re.M)
                m.setdefault(n.group(1) if n else os.path.basename(root), root)
                m.setdefault(os.path.basename(root), root)
        _idx[base] = m
    return _idx[base].get(ALIAS.get(nome, nome))
faltou = []
ALIAS = {'VibeSec-Skill': 'vibesec'}
SO_LINK = {'brag', 'design-taste-frontend'}  # pesadas (músicas ou bibliotecas grandes): só link

c = json.load(open(os.path.join(R,'catalogo.json'),encoding='utf-8'))
dest = os.path.join(R,'skills','terceiros'); n=0
for x in c:
    lic = LIVRES.get(x['origem'])
    if x['tipo']=='proprio': x['no_repo']=x['link']; continue
    x['no_repo']=''
    if not lic or x['nome'] in SO_LINK: continue
    src = achar_na_fonte(x['origem'], x['nome'])
    if not src: faltou.append(x['nome']); continue
    d = os.path.join(dest, x['nome'])
    if os.path.exists(d): shutil.rmtree(d)
    shutil.copytree(src, d, ignore=ign)
    us=os.path.join(d,'UPSTREAM-SOURCE.json')
    if os.path.exists(us):
        j=json.load(open(us,encoding='utf-8')); j.pop('review_report',None); json.dump(j,open(us,'w',encoding='utf-8'),indent=2)
    rev = os.popen('git -C "'+os.path.join(UP, x['origem'].replace('/','__'))+'" rev-parse HEAD').read().strip()
    lf = x['origem'].replace('/','__')+'.txt'
    autor = x['origem'] if x['nome']!='unslop' else 'Damir Sokolovsky'
    fonte = ('https://github.com/'+x['origem']) if x['nome']!='unslop' else '(publicação do autor)'
    open(os.path.join(d,'ORIGEM.md'),'w',encoding='utf-8').write(
f"""# Origem

Esta skill **não foi criada pelo autor do Arsenal Skills**. Autor: **{autor}**.

- Fonte oficial: {fonte}
- Licença: {lic} (texto completo em `../_licencas/{lf if x['nome']!='unslop' else 'ver SKILL.md'}`)
- Copiada da fonte oficial, sem alterações, em 15/12/2026 (commit {rev}). Para a versão mais nova, use a fonte oficial.
""")
    x['no_repo'] = 'skills/terceiros/'+x['nome']; x['licenca'] = lic; n+=1
json.dump(c,open(os.path.join(R,'catalogo.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('faltou na fonte:', faltou)
print('copiadas', n, '| só link:', [x['nome'] for x in c if not x['no_repo']])
