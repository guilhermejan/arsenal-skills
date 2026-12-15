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
out.append({'nome':'ecc','categoria':'Agentes e organização','descricao':'Everything Claude Code: pacote completo com mais de 300 skills, agentes, comandos e hooks para projetos grandes. Instala como plugin.','origem':'affaan-m/ECC','tipo':'plugin','link':GH+'affaan-m/ECC','recomendada':True,'por_que':'Pacote completo para projetos grandes: mais de 300 skills, agentes, comandos e automações. Instala como plugin.','licenca':'MIT'})
out.sort(key=lambda x:(not x['recomendada'], x['nome']!='skill-inspector', x['categoria'], x['nome']))
json.dump(out,open('catalogo.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
from collections import Counter
print(len(out), Counter(x['tipo'] for x in out), [x['nome'] for x in out if x['tipo']=='desconhecida'])
