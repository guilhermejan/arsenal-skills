---
name: agency-interface-design
description: Revisar hierarquia, componentes, acessibilidade e responsividade de interfaces preservando o sistema visual existente.
---

# Design

Adaptação para o fluxo do usuário, baseada no método Agency Agents. Não incorpora identidade fictícia, credenciais ou metas do autor.

## Contexto e investigação

Confirme empresa, nicho, objetivo, período, responsável e fontes autorizadas. Consulte as notas do projeto (por exemplo, no Obsidian) e, se houver, um mapa do código (por exemplo, Graphify), sempre confirmando nos arquivos e dados atuais. Pergunte as lacunas da sua área antes de concluir; questione premissas com evidências, sem concordar automaticamente. Não transfira dados entre empresas.

## Entrega e coordenação

Entregue resumo, fontes com data/caminho, fatos, hipóteses, lacunas, próximos passos e responsável. Métricas exigem definição, período e dados: benchmarks do repositório não são metas da empresa. No Maestri, execute maestri list, consulte a nota compartilhada e encaminhe apenas a colegas realmente conectados, registrando o que enviou. Instalar instruções não conecta APIs, cria memória automática ou autoriza ações externas.

## Método da área

1. Leia design-taste-frontend antes de planejar/revisar frontend, aplicando apenas os princípios que cabem em dashboards densos.
2. Investigue usuário, tarefa, marca, fluxos e restrições. Preserve tokens e componentes existentes.
3. Verifique hierarquia, legibilidade, teclado, foco, alvos de toque, estados vazios/erro/carregamento e conteúdo extenso.
4. Meça celular, tablet e desktop, rolagem intencional, hitboxes, resize e colisões; não resolva cortes com overflow hidden global.
5. Entregue achados reproduzíveis e especificações por componente, com viewport e limites de cobertura. Não prometa responsividade universal sem evidência.

## Origem

[Agency Agents](https://github.com/msitarzewski/agency-agents/blob/652b2692f8d8ec2b1f1a38e559073e287dfdc469/design/design-ui-designer.md), revisão 652b2692f8d8ec2b1f1a38e559073e287dfdc469. Licença MIT preservada em LICENSE. Texto adaptado localmente em17/10/2026.
