import json
c=json.load(open('catalogo.json',encoding='utf-8'))
L=['# Catálogo de skills','',f'{len(c)} skills. As **recomendadas** vêm primeiro. "Própria" = criada por mim, em `skills/`. "Cópia aqui" = skill de outro autor com licença livre, copiada em `skills/terceiros/` com o crédito. As demais ficam só na fonte original.','', '## ⭐ Recomendadas','','| Skill | Para quê | Origem |','|---|---|---|']
def orig(x):
    if x['tipo']=='proprio': return f"[própria]({x['link']})"
    if x.get('no_repo'): return f"[{x['origem']}]({x['link']}) · [cópia aqui]({x['no_repo']})"
    if x['link']: return f"[{x['origem']}]({x['link']})"
    return x['origem']
for x in c:
    if x['recomendada']: L.append(f"| `{x['nome']}` | {x['por_que']} | {orig(x)} |")
cats=sorted({x['categoria'] for x in c})
for cat in cats:
    xs=[x for x in c if x['categoria']==cat]
    L+=['',f'## {cat} ({len(xs)})','','| Skill | Para que serve | Origem |','|---|---|---|']
    for x in sorted(xs,key=lambda x:(-(x.get('estrelas') if x.get('estrelas') is not None else -1),x['nome'])):
        d=(x.get('serve') or x['descricao']).replace('|','/'); d=d if len(d)<180 else d[:177].rsplit(' ',1)[0]+'…'
        L.append(f"| `{x['nome']}`{' **(pago)**' if x.get('pago') else ''}{(' ⭐ ' + format(x['estrelas'], ',').replace(',', '.')) if x.get('estrelas') is not None else ''} | {d} | {orig(x)} |")
open('CATALOGO.md','w',encoding='utf-8').write('\n'.join(L)+'\n'); print(len(cats),'categorias')
