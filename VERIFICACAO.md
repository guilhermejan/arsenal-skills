# Verificação de segurança das skills do repositório

**Data:** 15/12/2026
**Escopo:** as 154 skills guardadas em `skills/`: 51 próprias e 103 de outros autores, copiadas sem alteração da fonte oficial. São 1.095 arquivos.
**Resultado:** nada malicioso encontrado.

## O que foi verificado

- Download e execução de scripts da internet, nos formatos `curl | sh`, `wget | sh` e `irm | iex`.
- Leitura de arquivos sensíveis, como `.ssh`, credenciais da AWS, cookies e senhas do navegador, carteiras de criptomoeda e `.git-credentials`.
- Instruções escondidas para enganar o Claude, do tipo "ignore as instruções anteriores" ou "não conte para o usuário".
- Caracteres invisíveis no texto.
- Código ofuscado: `eval`, `new Function`, base64 decodificado e executado.
- Todos os endereços de internet que os scripts acessam.
- Hooks que rodariam sozinhos em toda conversa.

## Achados (não maliciosos, mas bom saber)

- **`media-use` (HeyGen):** manda estatísticas de uso para o PostHog da HeyGen. Segundo o próprio aviso da skill, vão o tipo de mídia e o provedor, nunca textos, nomes de arquivo ou caminhos. Se a pessoa entrar na conta HeyGen, vão junto o e-mail e o usuário dela. Para desligar, use `DO_NOT_TRACK=1` ou `HYPERFRAMES_NO_TELEMETRY=1`.
- **`watch`:** se o `uv` não estiver instalado, o script de configuração o instala com o instalador oficial (`astral.sh`).
- **Caracteres invisíveis:**
  - `break-ui` usa um emoji composto como dado de teste;
  - `improve-animations` usa um espaço invisível antes de blocos de código no modelo de plano.
  - Os dois são inofensivos.
- **`impeccable`:** inclui a biblioteca `modern-screenshot` minificada, que é open source.
- **Os demais endereços acessados** são APIs dos próprios serviços que cada skill usa, como Cloudflare, ElevenLabs, Openverse, Google, Freesound e Pixabay, além de endereços de exemplo usados em testes.

## Limites

- As skills que ficam só no link da fonte não estão no repositório e não entram nesta verificação. Elas podem mudar na fonte, por isso o roteiro de instalação manda revisar cada uma com a skill-inspector na hora.
- A verificação foi feita por leitura e varredura automática de padrões de risco. O CLI SkillSpector não estava disponível.
- Nenhuma verificação é garantia absoluta.
