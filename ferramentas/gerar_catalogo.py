"""Gera catalogo.json a partir do inventário local (inv.json) e das regras de origem abaixo."""
import json, sys, re
inv = json.load(open(sys.argv[1], encoding='utf-8'))
GH = 'https://github.com/'
def src(n):
    P = [
      (r'^(brainstorming|dispatching-parallel-agents|executing-plans|finishing-a-development-branch|receiving-code-review|requesting-code-review|subagent-driven-development|systematic-debugging|test-driven-development|using-git-worktrees|verification-before-completion|writing-plans|writing-skills)$', 'obra/superpowers', 'Programação e qualidade', 'repo'),
      (r'^diagnosing-superpowers$', 'prime-radiant-inc/superpowers-evals', 'Programação e qualidade', 'repo'),
      (r'^(agents-sdk|basin|cf-cli|cloudflare|cloudflare-email-service|cloudflare-one|cloudflare-one-migrations|durable-objects|gateway-workers|k2|nextjs-on-cloudflare|sandbox-migrate-to-next|sandbox-next|sandbox-stable|turnstile-spin|web-perf|workers-best-practices|workers-profiling|wrangler)$', 'cloudflare/skills', 'Sites, nuvem e deploy', 'repo'),
      (r'^remotion-', 'remotion-dev/skills', 'Vídeo e animação', 'repo'),
      (r'^(hyperframes|hyperframes-cli|hyperframes-registry|gsap|media-use|reverse-any-video|style-sampling|website-to-hyperframes)$', 'heygen-com/hyperframes', 'Vídeo e animação', 'repo'),
      (r'^(emil-design-eng|animate|animate-expo|animation-performance|animation-vocabulary|apple-design|ask-sonner|break-ui|find-animation-opportunities|improve-animations|remove-animations|review-animations|mobile-native|pick-ui-library|prototype|write-swift)$', 'emilkowalski/skills', 'Design e frontend', 'repo'),
      (r'^(breakdown|dan-koe|graph|kurzgesagt|low-poly|map-route|minecraft|minimalistic-graphics|stick-figure|zach-3d-films|zach-d-films)$', 'artemnovitckii/claude-animation-skills', 'Vídeo e animação', 'repo'),
      (r'^(faceless-channel|narrator|subtitles)$', 'plugin Higgsfield', 'Vídeo e animação', 'plugin'),
      (r'^ig-|^instagram-marketing$', 'sergebulaev/instagram-skills', 'Marketing e redes sociais', 'repo'),
      (r'^(bigquery-basics|finding-google-skills|google-(ads|analytics)-|data-manager-)', 'google/skills', 'Dados, Google Ads e métricas', 'repo'),
      (r'^(find-security-vulnerabilities-in-code|fix-security-vulnerabilities-with-strix)$', 'usestrix/strix', 'Segurança', 'repo'),
      (r'^differential-review$', 'trailofbits/skills', 'Segurança', 'repo'),
      (r'^VibeSec-Skill$', 'BehiSecc/VibeSec-Skill', 'Segurança', 'repo'),
      (r'^skill-inspector$', 'NVIDIA/SkillSpector', 'Segurança', 'repo'),
      (r'^(design-system|marketing-campaign|team-agent-orchestration|workspace-surface-audit)$', 'affaan-m/ECC', 'Agentes e organização', 'repo'),
      (r'^(cli-anything-blender|cli-hub-meta-skill)$', 'HKUDS/CLI-Anything', 'Vídeo e animação', 'repo'),
      (r'^find-skills$', 'vercel-labs/skills', 'Agentes e organização', 'repo'),
      (r'^graphify$', 'Graphify-Labs/graphify', 'Agentes e organização', 'repo'),
      (r'^impeccable$', 'pbakaus/impeccable', 'Design e frontend', 'repo'),
      (r'^design-taste-frontend$', 'Leonxlnx/taste-skill', 'Design e frontend', 'repo'),
      (r'^humanizer-pt-br$', 'mackswendhell/humanizer-pt-br', 'Escrita e conteúdo', 'repo'),
      (r'^brag$', 'latent-spaces/brag', 'Design e frontend', 'repo'),
      (r'^upload-post$', 'Upload-Post/upload-post-skills', 'Marketing e redes sociais', 'repo'),
      (r'^lemo-opuscar$', 'lemomo-ai/lemo-opuscar', 'Vídeo e animação', 'repo'),
      (r'^google-maps-scraper$', 'gosom/google-maps-scraper', 'Vendas e prospecção', 'repo'),
      (r'^watch$', 'bradautomates/claude-video', 'Vídeo e animação', 'repo'),
      (r'^unslop$', 'Damir Sokolovsky (CC-BY-4.0)', 'Design e frontend', 'autor'),
      (r'^maestri', 'app Maestri', 'Agentes e organização', 'app'),
      (r'^(content|delivery|finance|ops|research|sales|strategy)-', 'proprio', None, 'proprio'),
      (r'^agency-', 'proprio (adaptação de msitarzewski/agency-agents, MIT)', 'Negócios (agência)', 'proprio'),
      (r'^(corte-de-pausas|imagem-por-frase|legenda-no-tempo|projeto-premiere|video-vertical)$', 'proprio', 'Vídeo e animação', 'proprio'),
    ]
    for rx, s, cat, kind in P:
        if re.search(rx, n): return s, cat, kind
    return None, None, None
CATPRE = {'content':'Escrita e conteúdo','delivery':'Negócios (entrega ao cliente)','finance':'Negócios (financeiro)','ops':'Negócios (operações)','research':'Pesquisa','sales':'Vendas e prospecção','strategy':'Negócios (estratégia)'}
# Skills privadas (de empresa ou com dados pessoais) ficam de fora.
# Liste uma por linha em ferramentas/privadas.txt (arquivo local, fora do Git).
import os
_pv = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'privadas.txt')
PRIVADAS = set(open(_pv, encoding='utf-8').read().split()) if os.path.exists(_pv) else set()
RECOMENDADAS = {
 'skill-inspector':'Revisa qualquer skill ANTES de instalar. Use sempre, é a primeira a instalar.',
 'find-skills':'Procura e instala skills novas por você.',
 'brainstorming':'Antes de criar qualquer coisa, organiza a ideia com perguntas.',
 'systematic-debugging':'Quando algo quebra: acha a causa antes de sair mexendo.',
 'verification-before-completion':'Obriga a conferir que funcionou antes de dizer que terminou.',
 'design-taste-frontend':'Sites e landing pages com cara profissional, sem visual genérico de IA.',
 'impeccable':'Revisa e melhora qualquer interface: layout, cores, textos, acessibilidade.',
 'emil-design-eng':'Animações e detalhes de interface que parecem de produto caro.',
 'humanizer-pt-br':'Tira o jeito de texto de IA dos seus textos em português.',
 'hyperframes':'Cria vídeos e animações em HTML: legendas, títulos, transições.',
 'remotion-best-practices':'Vídeos programados em React (Remotion), com boas práticas.',
 'watch':'O Claude assiste a um vídeo (link ou arquivo) e responde sobre ele.',
 'graphify':'Mapeia um projeto inteiro para o Claude entender sem ler tudo.',
 'VibeSec-Skill':'Ajuda a escrever sites e apps sem falhas de segurança comuns.',
}
PT = {
 'corte-de-pausas':'Corta as pausas e silêncios de um vídeo de fala gravado para a câmera.',
 'imagem-por-frase':'Escolhe e baixa uma imagem ou vídeo gratuito para cada frase da narração (Pixabay).',
 'legenda-no-tempo':'Gera legenda em frases curtas, sincronizada com a fala.',
 'projeto-premiere':'Monta o projeto do Premiere de um vídeo já cortado.',
 'video-vertical':'Transforma vídeo deitado (16:9) em vertical para Reels/TikTok.',
}
out=[]
for e in inv:
    n=e['name']
    if n in PRIVADAS: continue
    s,cat,kind=src(n)
    if cat is None and kind=='proprio': cat=CATPRE[n.split('-')[0]]
    if s is None: s,cat,kind='origem não confirmada','Outras','desconhecida'
    url = GH+s if kind=='repo' else ''
    if kind=='proprio': url='skills/'+n
    d = PT.get(n) or e['desc']
    d = re.sub(r'\s+',' ',d).strip()
    out.append({'nome':n,'categoria':cat,'descricao':d,'origem':s,'tipo':kind,'link':url,
                'recomendada':n in RECOMENDADAS,'por_que':RECOMENDADAS.get(n,''),
                'licenca':e['license'] or ''})
EXTRAS = [
 ('docx','Cria e edita documentos do Word.'),('pdf','Lê, cria, junta e preenche PDFs.'),
 ('pptx','Cria e edita apresentações do PowerPoint.'),('xlsx','Cria e edita planilhas do Excel.'),
 ('skill-creator','Ajuda a criar e melhorar as suas próprias skills.')]
for n,d in EXTRAS:
    out.append({'nome':n,'categoria':'Documentos e planilhas','descricao':d,'origem':'anthropics/skills','tipo':'repo','link':GH+'anthropics/skills','recomendada':False,'por_que':'','licenca':'ver repositório'})
out.append({'nome':'ecc','categoria':'Agentes e organização','descricao':'Everything Claude Code: pacote com centenas de skills, agentes, comandos e hooks próprios (aqui conta como um item só) para projetos grandes. Instala como plugin.','origem':'affaan-m/ECC','tipo':'plugin','link':GH+'affaan-m/ECC','recomendada':True,'por_que':'Pacote completo para projetos grandes: um pacote só, com centenas de skills, agentes, comandos e automações dentro. Instala como plugin.','licenca':'MIT'})
out.append({'nome':'stitch-skills','categoria':'Design e frontend','descricao':'16 skills do Google para criar telas de app e sites a partir de um pedido, com o Stitch (design system, componentes, exportar para código).','origem':'google-labs-code/stitch-skills','tipo':'repo','link':GH+'google-labs-code/stitch-skills','recomendada':True,'por_que':'Seu designer: telas de app a partir de um pedido. Instale: npx skills add google-labs-code/stitch-skills (precisa da conta e do MCP do Stitch).','licenca':'Apache-2.0'})
out.append({'nome':'video-shotcraft','categoria':'Vídeo e animação','descricao':'Filmes promocionais com cara de cinema a partir do seu próprio site, editáveis, feitos com Remotion (152 receitas de plano).','origem':'Vincentwei1021/video-shotcraft','tipo':'repo','link':GH+'Vincentwei1021/video-shotcraft','recomendada':True,'por_que':'Seu editor de vídeo: promo do seu produto a partir do site. Instale: npx skills add Vincentwei1021/video-shotcraft','licenca':'Apache-2.0'})
out.append({'nome':'knowledge-work-plugins','categoria':'Agentes e organização','descricao':'Plugins oficiais da Anthropic para trabalho do dia a dia: vendas, jurídico, finanças, marketing, RH, suporte, dados e produto.','origem':'anthropics/knowledge-work-plugins','tipo':'plugin','link':GH+'anthropics/knowledge-work-plugins','recomendada':True,'por_que':'Um time inteiro (vendas, jurídico, finanças...) em plugins oficiais da Anthropic. No terminal: claude plugin marketplace add anthropics/knowledge-work-plugins e depois claude plugin install sales@knowledge-work-plugins (troque sales pela área).','licenca':'Apache-2.0'})
out.append({'nome':'obsidian-skills','categoria':'Agentes e organização','descricao':'Skills oficiais do Obsidian: o Claude passa a escrever notas, Bases e Canvas no formato certo do seu cofre.','origem':'obsidianmd/obsidian-skills','tipo':'plugin','link':GH+'obsidianmd/obsidian-skills','recomendada':True,'por_que':'Oficial do Obsidian: ensina o Claude a escrever direito no seu cérebro. No Claude Code: /plugin marketplace add obsidianmd/obsidian-skills e /plugin install obsidian@obsidian-skills','licenca':'MIT'})
out.append({'nome':'marketingskills','categoria':'Marketing e redes sociais','descricao':'53 skills de marketing: conversão (CRO), copy, SEO, anúncios, e-mail, lançamentos, preço e analytics.','origem':'coreyhaines31/marketingskills','tipo':'repo','link':GH+'coreyhaines31/marketingskills','recomendada':True,'por_que':'Seu time de marketing: copy, SEO, anúncios e conversão. Instale: npx skills add coreyhaines31/marketingskills (ou escolha com --skill).','licenca':'MIT'})
out.append({'nome':'rea','categoria':'Segurança','descricao':'Reverse Engineer Anything: engenharia reversa com agentes, do comportamento de um app até binários nativos, apps Electron/JavaScript, Android e firmware. Plugin com servidor MCP local.','origem':'morluto/rea','tipo':'plugin','link':GH+'morluto/rea','recomendada':False,'por_que':'Para entender por dentro um app, site ou programa (seu ou com autorização). Instale: npx rea-agents setup (precisa do Node.js; pode instalar Ghidra/Hopper para análise de binários).','licenca':'MIT'})
out.append({'nome':'earshot','categoria':'Vídeo e animação','descricao':'Efeitos sonoros para agentes: você descreve em palavras e ele cria o som em código (CPU, sem modelo de IA). Inclui a skill real-sound, que monta a trilha de vídeos feitos em código com gravações reais licenciadas.','origem':'Leonxlnx/earshot','tipo':'repo','link':GH+'Leonxlnx/earshot','recomendada':True,'por_que':'Tira a cara de IA do som dos seus vídeos: cria o efeito certo em código e encaixa no quadro. Skills: npx skills add Leonxlnx/earshot. Ferramenta: pip install "earshot @ git+https://github.com/Leonxlnx/earshot" (instale pelo GitHub; o nome no PyPI é de outro projeto).','licenca':'MIT'})
out.append({'nome':'openverse-api','categoria':'Vídeo e animação','descricao':'API aberta do WordPress para buscar e baixar mais de 5 milhões de áudios e imagens com licença Creative Commons ou domínio público.','origem':'WordPress/openverse','tipo':'app','link':GH+'WordPress/openverse','recomendada':False,'por_que':'O agente busca sons e imagens abertos sem instalar nada: https://api.openverse.org/v1/audio/?q=whoosh. Confira a licença de cada arquivo (evite NC em anúncios).','licenca':'MIT'})
out.append({'nome':'screenshot-to-code','categoria':'Design e frontend','descricao':'Transforma print, mockup, Figma ou gravação de tela em código HTML/Tailwind, React ou Vue. Versão hospedada em screenshottocode.com ou local com chave de API.','origem':'abi/screenshot-to-code','tipo':'app','link':GH+'abi/screenshot-to-code','recomendada':False,'por_que':'Ponto de partida rápido: de uma imagem de tela para código. Use como base e refine depois; não copie o site de outra empresa.','licenca':'MIT'})
out.append({'nome':'free-claude-code','categoria':'Agentes e organização','descricao':'Proxy local que faz o Claude Code, o Codex e outros usarem modelos de 61 provedores, muitos com cota grátis (NVIDIA NIM, OpenRouter, locais).','origem':'Alishahryar1/free-claude-code','tipo':'app','link':GH+'Alishahryar1/free-claude-code','recomendada':False,'por_que':'Usa modelos grátis no Claude Code. Atenção: muda o ANTHROPIC_BASE_URL do Claude, seus prompts vão para o provedor escolhido (não use com dados de clientes) e o instalador baixa e roda outros instaladores. Licença AGPL-3.0.','licenca':'AGPL-3.0'})
out.append({'nome':'pentagi','categoria':'Segurança','descricao':'Sistema de agentes de IA autônomos para testes de invasão (pentest), self-hosted com Docker Compose, isolado em contêineres e com mais de 10 provedores de modelo.','origem':'vxcontrol/pentagi','tipo':'app','link':GH+'vxcontrol/pentagi','recomendada':False,'por_que':'Um time de pentest com IA para testar a segurança do SEU site ou app. Só use em sistemas seus ou com autorização por escrito. Precisa de Docker e chave de API de um modelo.','licenca':'MIT'})
out.append({'nome':'ponytail','categoria':'Programação e qualidade','descricao':'Modo "dev sênior preguiçoso": força a solução mais simples e curta que funciona (YAGNI, biblioteca padrão primeiro). O autor mede -45% de tokens e -26% de custo.','origem':'dietrichgebert/ponytail','tipo':'plugin','link':GH+'dietrichgebert/ponytail','recomendada':True,'por_que':'Gasta menos tokens e escreve menos código para programar. É sempre ligado (hooks em toda conversa): ative por projeto de código, não em vídeo/design. No Claude Code: /plugin marketplace add DietrichGebert/ponytail e /plugin install ponytail@ponytail','licenca':'MIT'})
out.append({'nome':'seo-god','categoria':'Marketing e redes sociais','descricao':'Operador de SEO para o seu próprio site: audita e corrige com OpenSEO, mede posições e o Google Search Console, trabalha para ser citado pelo ChatGPT e agenda tudo diariamente. Caminho grátis, sem chaves pagas.','origem':'AKCodez/seo-god','tipo':'repo','link':GH+'AKCodez/seo-god','recomendada':True,'por_que':'SEO do seu site de graça: auditoria, correções, posições e aparecer nas respostas das IAs. Precisa do Docker. Instale: git clone https://github.com/AKCodez/seo-god ~/.claude/skills/seo-god','licenca':'MIT'})
out.append({'nome':'reverse-api-engineer','categoria':'Programação e qualidade','descricao':'Transforma o site que não tem API num cliente de API tipado (Python, TypeScript, Go e mais): um navegador faz a tarefa enquanto ele lê o tráfego real.','origem':'kalil0321/reverse-api-engineer','tipo':'repo','link':GH+'kalil0321/reverse-api-engineer','recomendada':False,'por_que':'Automatizar um site que não tem API (seu ou com permissão). Skill: npx skills add kalil0321/reverse-api-engineer; ferramenta: uv tool install reverse-api-engineer.','licenca':'MIT'})
out.append({'nome':'calculadora-rtc','categoria':'Negócios (financeiro)','descricao':'Calculadora oficial da Receita Federal da Reforma Tributária do Consumo (CBS, IBS e Imposto Seletivo, LC 214/2025), regime regular: API REST local que calcula, consulta tabelas oficiais e gera/valida o XML da nota.','origem':'ReceitaFederal/calculadora-rtc-regime-regular','tipo':'app','link':GH+'ReceitaFederal/calculadora-rtc-regime-regular','recomendada':False,'por_que':'Calcular CBS/IBS da reforma tributária com a ferramenta oficial da Receita, de graça. Roda localmente (Java ou Docker); bom para sistemas que emitem nota.','licenca':'MIT'})
out.append({'nome':'mirofish','categoria':'Pesquisa','descricao':'Motor de "inteligência de enxame": cria milhares de agentes a partir de um material (notícia, relatório, rascunho de política) e simula como a situação evolui, gerando um relatório de previsão.','origem':'666ghj/MiroFish','tipo':'app','link':GH+'666ghj/MiroFish','recomendada':False,'por_que':'Simular cenários ("e se lançarmos isso?") antes de decidir. Open source: precisa de Docker e de um modelo de IA, que pode ser local (Ollama) ou grátis, e do Zep, que tem cota mensal grátis. Licença AGPL-3.0.','licenca':'AGPL-3.0'})
out.append({'nome':'youtube-agent-skill','categoria':'Vídeo e animação','descricao':'11 skills para tocar um canal no YouTube: roteiro com 21 fórmulas de gancho, título e thumbnail juntos, cortes pela transcrição, capítulos, Shorts, SEO, retenção, comentários, plano de postagem e o que está viralizando no nicho. Sem chave de API.','origem':'jakeschincariol/youtube-agent-skill','tipo':'plugin','link':GH+'jakeschincariol/youtube-agent-skill','recomendada':True,'por_que':'Para quem cria conteúdo no YouTube: do roteiro ao título, thumbnail, Shorts e retenção. Grátis, sem chave. No Claude Code: /plugin marketplace add Jakeschincariol/youtube-agent-skill e /plugin install youtube-agent','licenca':'MIT'})
out.append({'nome':'youtube-skill','categoria':'Vídeo e animação','descricao':'Gerencia o YouTube pela API oficial: envia vídeos, organiza playlists, pesquisa e exporta listas. Precisa de credenciais OAuth do Google Cloud.','origem':'idanbeck/claude-skills','tipo':'repo','link':GH+'idanbeck/claude-skills','recomendada':False,'por_que':'Enviar vídeos e mexer em playlists pelo Claude. Projeto pequeno e sem licença: só link, e revise antes. Exige criar credenciais OAuth no Google Cloud (nunca cole no chat).','licenca':'sem licença'})
_d={'nome': 'doomscroll', 'categoria': 'Pesquisa', 'descricao': 'Rola X, TikTok, YouTube, Reddit, Hacker News e Product Hunt sobre um assunto nas últimas horas e devolve só os posts que valem a pena, agrupados por história, com links. Lembra o que já mostrou. Roda no treg (catálogo de ferramentas pago por chamada).', 'origem': 'superdesigndev/treg', 'tipo': 'app', 'recomendada': False, 'por_que': 'Saber o que está bombando sobre um assunto sem rolar o feed. É pago por chamada (centavos por busca; o treg dá US$ 1 de crédito inicial) e precisa de conta no treg.to. O instalador oficial é curl | sh: leia antes. Licença Apache 2.0 com termos extras.', 'licenca': 'Apache-2.0 + termos extras'}
_d['link']=GH+'superdesigndev/treg/tree/main/skills/doomscroll'
out.append(_d)
out.sort(key=lambda x:(not x['recomendada'], x['nome']!='skill-inspector', x['categoria'], x['nome']))
# Apelidos do mesmo conteúdo ficam fora (zach-3d-films é a zach-d-films com outro nome)
DUPLICADAS={'zach-3d-films'}
out=[_x for _x in out if _x['nome'] not in DUPLICADAS]
# Ferramentas que cobram para usar (créditos, API ou plano): ganham a etiqueta "pago" no site
PAGOS={'doomscroll'}  # open source que roda com modelo local/grátis NÃO entra aqui
for _x in out: _x['pago']=_x['nome'] in PAGOS
# Estrelas do GitHub do repositório de origem (ferramentas/buscar_estrelas.py). Skills próprias ficam sem número.
_estrelas=__import__("json").load(open('ferramentas/estrelas.json',encoding='utf-8')) if os.path.exists('ferramentas/estrelas.json') else {'repos':{}}
for _x in out:
    _r=_x['origem'] if _x['tipo']!='proprio' else None
    _x['estrelas']=_estrelas['repos'].get(_r) if _r else None
# "para que serve": frase curta em PT e EN para TODAS as skills (ferramentas/para_que_serve.json)
import json as _json
_serve=_json.load(open('ferramentas/para_que_serve.json',encoding='utf-8'))
_faltam=[_x['nome'] for _x in out if _x['nome'] not in _serve]
assert not _faltam, 'falta "para que serve" de: '+', '.join(_faltam)
for _x in out: _x['serve'], _x['serve_en'] = _serve[_x['nome']]
# no_repo: onde a skill está neste repositório (vazio = só link para a fonte oficial).
# Preenchido a partir das pastas existentes, para não se perder quando o catálogo é regenerado.
import os as _os
for _x in out:
    if _x['tipo']=='proprio': _x['no_repo']=_x['link']
    elif _os.path.isfile(_os.path.join('skills','terceiros',_x['nome'],'SKILL.md')): _x['no_repo']='skills/terceiros/'+_x['nome']
    else: _x['no_repo']=''
json.dump(out,open('catalogo.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
from collections import Counter
print(len(out), Counter(x['tipo'] for x in out), [x['nome'] for x in out if x['tipo']=='desconhecida'])
