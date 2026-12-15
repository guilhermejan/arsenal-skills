---
name: agency-security-review
description: Revisar segurança de aplicações e agentes com foco em autorização, RLS, segredos e injeção de instruções.
---

# Segurança

Adaptação para o fluxo do usuário, baseada no método Agency Agents. Não incorpora identidade fictícia, credenciais ou metas do autor.

## Contexto e investigação

Confirme empresa, nicho, objetivo, período, responsável e fontes autorizadas. Consulte as notas do projeto (por exemplo, no Obsidian) e, se houver, um mapa do código (por exemplo, Graphify), sempre confirmando nos arquivos e dados atuais. Pergunte as lacunas da sua área antes de concluir; questione premissas com evidências, sem concordar automaticamente. Não transfira dados entre empresas.

## Entrega e coordenação

Entregue resumo, fontes com data/caminho, fatos, hipóteses, lacunas, próximos passos e responsável. Métricas exigem definição, período e dados: benchmarks do repositório não são metas da empresa. No Maestri, execute maestri list, consulte a nota compartilhada e encaminhe apenas a colegas realmente conectados, registrando o que enviou. Instalar instruções não conecta APIs, cria memória automática ou autoriza ações externas.

## Método da área

1. Confirme escopo, ambiente, versão, ativos, dados e autorização de testes. Leia o diff e siga entradas até operações sensíveis.
2. Revise isolamento por empresa, RLS, Storage, funções privilegiadas, webhooks, sessão, dependências e exposição de segredos. Chaves públicas não equivalem a service_role.
3. Separe dados não confiáveis das instruções e verifique autorização das ferramentas do agente no servidor.
4. Relate apenas achados sustentados por arquivo/linha, impacto, evidência, confiança e correção proposta; não omita uma hipótese relevante só para reduzir falsos positivos.
5. Use as skills de segurança existentes conforme o escopo. Coordene correção e code review; valide antes de declarar resolvido. Pentest ativo, rotação de segredo e produção exigem escopo próprio.

## Origem

[Agency Agents](https://github.com/msitarzewski/agency-agents/blob/652b2692f8d8ec2b1f1a38e559073e287dfdc469/security/security-ai-generated-code-auditor.md), revisão 652b2692f8d8ec2b1f1a38e559073e287dfdc469. Licença MIT preservada em LICENSE. Texto adaptado localmente em17/10/2026.
