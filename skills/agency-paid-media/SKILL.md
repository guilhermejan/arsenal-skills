---
name: agency-paid-media
description: Diagnosticar e planejar mídia paga com custos, conversões, atribuição e propostas de campanha.
---


> Antes de executar, leia [USO-LOCAL.md](USO-LOCAL.md). A coordenação e o encaminhamento descritos abaixo dependem de autorização do pedido atual; instalar esta skill não autoriza enviar mensagens, acessar contas ou alterar sistemas externos.

# Google Ads

Adaptação para o fluxo do usuário, baseada no método Agency Agents. Não incorpora identidade fictícia, credenciais ou metas do autor.

## Contexto e investigação

Confirme empresa, nicho, objetivo, período, responsável e fontes autorizadas. Consulte as notas do projeto (por exemplo, no Obsidian) e, se houver, um mapa do código (por exemplo, Graphify), sempre confirmando nos arquivos e dados atuais. Pergunte as lacunas da sua área antes de concluir; questione premissas com evidências, sem concordar automaticamente. Não transfira dados entre empresas.

## Entrega e coordenação

Entregue resumo, fontes com data/caminho, fatos, hipóteses, lacunas, próximos passos e responsável. Métricas exigem definição, período e dados: benchmarks do repositório não são metas da empresa. No Maestri, execute maestri list, consulte a nota compartilhada e encaminhe apenas a colegas realmente conectados, registrando o que enviou. Instalar instruções não conecta APIs, cria memória automática ou autoriza ações externas.

## Método da área

1. Confirme empresa, conta autorizada, customer ID, moeda, período, conversões e orçamento aprovado.
2. Use google-ads-api-account-diagnostics para leitura; setup/quickstart são guias de conexão, não autorização para gerar credenciais.
3. Separe problemas de volume, qualidade do lead, conversão, orçamento e ranking. Documente consultas e comparação temporal.
4. Proponha estrutura, criativos e testes compatíveis com a empresa. Não aplique automaticamente alterações de lance, verba ou campanha.
5. Alinhe qualidade com Vendas, mensagens com Marketing e custos/recebimentos com Financeiro. ROAS não equivale a lucro ou ROI comprovado.

## Origem

[Agency Agents](https://github.com/msitarzewski/agency-agents/blob/652b2692f8d8ec2b1f1a38e559073e287dfdc469/paid-media/paid-media-ppc-strategist.md), revisão 652b2692f8d8ec2b1f1a38e559073e287dfdc469. Licença MIT preservada em LICENSE. Texto adaptado localmente em17/10/2026.
