"""Gera OCASIOES.md (PT) e OCCASIONS.md (EN) a partir de ocasioes.json e catalogo.json.
Também gera modelos-contexto/CLAUDE-escolha.md e CLAUDE-choice.md (a regra "melhor e mais barato")."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://claudestartshere.vercel.app'
oc = json.load(open(os.path.join(R, 'ocasioes.json'), encoding='utf-8'))
cat = {x['nome']: x for x in json.load(open(os.path.join(R, 'catalogo.json'), encoding='utf-8'))}
faltam = sorted({n for o in oc for n in o['melhor'] + o['barato'] if n not in cat})
assert not faltam, 'ocasioes.json cita skills fora do catálogo: ' + ', '.join(faltam)

REGRA = {
 'pt': f"""# Regra: sempre o melhor e o mais barato

Vale para toda tarefa, em toda conversa.

1. **Entenda o que eu faço.** Veja em qual ocasião do guia {SITE}/ocasioes.md a tarefa se encaixa e use as skills indicadas ali que estiverem instaladas. Para cada ocasião o guia diz o que é **melhor** e o que é **mais barato**.
2. **Use obrigatoriamente a opção mais barata que entrega o resultado.** Primeiro o que é grátis e roda no meu computador; depois o que é grátis na nuvem; serviço pago (créditos, API, geração de imagem/vídeo/voz por IA, anúncios) só com orçamento antes e o meu ok.
3. **Na dúvida, pergunte.** Se não estiver claro o que eu quero, qual opção usar, quanto custa ou se há risco, pergunte antes de fazer, uma pergunta por vez.
4. **Falta uma skill indicada?** Avise, diga para que ela serve e ofereça instalar. Antes de instalar, revise com o skill-inspector.
5. **No fim, diga o que usou** e quanto custou (ou que foi grátis).
""",
 'en': f"""# Rule: always the best and the cheapest

Applies to every task, in every conversation.

1. **Understand what I do.** Find which occasion in the guide {SITE}/occasions.md the task fits and use the skills listed there that are installed. For each occasion the guide says what is **best** and what is **cheapest**.
2. **Always use the cheapest option that gets the result.** First what is free and runs on my computer; then what is free in the cloud; paid services (credits, APIs, AI image/video/voice generation, ads) only with a quote first and my ok.
3. **When in doubt, ask.** If it is unclear what I want, which option to use, what it costs or whether there is a risk, ask before doing it, one question at a time.
4. **Missing a recommended skill?** Say so, explain what it is for and offer to install it. Review it with skill-inspector before installing.
5. **At the end, say what you used** and what it cost (or that it was free).
"""}
T = {
 'pt': dict(titulo='# O melhor e o mais barato para cada ocasião', intro='O Claude usa este guia para entender o que a pessoa faz, recomendar o que é bom e escolher sempre a opção mais barata que entrega o resultado.', quem='Para quem', melhor='Melhores', barato='Mais barato', custo='Custo', pago='pago', regra='A regra que vai no CLAUDE.md da pessoa', serve='serve'),
 'en': dict(titulo='# The best and the cheapest for each occasion', intro="Claude uses this guide to understand what the person does, recommend what is good, and always pick the cheapest option that gets the result.", quem='Who it is for', melhor='Best', barato='Cheapest', custo='Cost', pago='paid', regra="The rule that goes in the person's CLAUDE.md", serve='serve_en'),
}
for lang, nome in (('pt', 'OCASIOES.md'), ('en', 'OCCASIONS.md')):
    t = T[lang]
    L = [t['titulo'], '', ('🇺🇸 [English](OCCASIONS.md)' if lang == 'pt' else '🇧🇷 [Português](OCASIOES.md)'), '', t['intro'], '']
    for o in oc:
        nm, quem = o[lang]
        L += [f'## {nm}', '', f"**{t['quem']}:** {quem}", '', f"**{t['melhor']}:**"]
        L += [f"- `{n}`{' **(' + t['pago'] + ')**' if cat[n].get('pago') else ''}: {cat[n][t['serve']]}" for n in o['melhor']]
        L += ['', f"**{t['barato']}:** " + ', '.join(f'`{n}`' for n in o['barato']), '', f"**{t['custo']}:** {o['custo'][0 if lang == 'pt' else 1]}", '']
    L += ['---', '', f"## {t['regra']}", '', '```markdown', REGRA[lang].strip(), '```', '']
    open(os.path.join(R, nome), 'w', encoding='utf-8').write('\n'.join(L))
open(os.path.join(R, 'modelos-contexto', 'CLAUDE-escolha.md'), 'w', encoding='utf-8').write(REGRA['pt'])
open(os.path.join(R, 'modelos-contexto', 'CLAUDE-choice.md'), 'w', encoding='utf-8').write(REGRA['en'])
print('ocasiões:', len(oc))
