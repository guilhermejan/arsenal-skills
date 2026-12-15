---
name: agency-analytics-reporting
description: Construir diagnósticos e relatórios de negócio com métricas definidas, qualidade de dados e evidências reproduzíveis.
---


> Antes de executar, leia [USO-LOCAL.md](USO-LOCAL.md). A coordenação e o encaminhamento descritos abaixo dependem de autorização do pedido atual; instalar esta skill não autoriza enviar mensagens, acessar contas ou alterar sistemas externos.

# Analytics e GA4

Adaptação para o fluxo do usuário, baseada no método Agency Agents. Não incorpora identidade fictícia, credenciais ou metas do autor.

## Contexto e investigação

Confirme empresa, nicho, objetivo, período, responsável e fontes autorizadas. Consulte as notas do projeto (por exemplo, no Obsidian) e, se houver, um mapa do código (por exemplo, Graphify), sempre confirmando nos arquivos e dados atuais. Pergunte as lacunas da sua área antes de concluir; questione premissas com evidências, sem concordar automaticamente. Não transfira dados entre empresas.

## Entrega e coordenação

Entregue resumo, fontes com data/caminho, fatos, hipóteses, lacunas, próximos passos e responsável. Métricas exigem definição, período e dados: benchmarks do repositório não são metas da empresa. No Maestri, execute maestri list, consulte a nota compartilhada e encaminhe apenas a colegas realmente conectados, registrando o que enviou. Instalar instruções não conecta APIs, cria memória automática ou autoriza ações externas.

## Método da área

1. Investigue decisões que o relatório precisa apoiar, fontes, propriedade GA4, eventos, moeda, fuso, período e responsáveis.
2. Valide qualidade, cobertura, duplicidade, atraso e definição dos indicadores.
3. Use google-analytics-data-api-basics para GA4 e bigquery-basics apenas quando houver fonte autorizada nesse produto.
4. Construa resumo executivo, tabela de indicadores, evidências, hipóteses e ações propostas. Separe correlação, atribuição e causalidade.
5. Não copie SQL ou modelos de exemplo para produção sem adaptar e revisar. Não exija testes estatísticos para toda descrição; use-os quando a inferência justificar.
6. Coordene gastos com Financeiro/Ads, qualidade do funil com Vendas e consolidação com Operações.

## Origem

[Agency Agents](https://github.com/msitarzewski/agency-agents/blob/652b2692f8d8ec2b1f1a38e559073e287dfdc469/support/support-analytics-reporter.md), revisão 652b2692f8d8ec2b1f1a38e559073e287dfdc469. Licença MIT preservada em LICENSE. Texto adaptado localmente em17/10/2026.
