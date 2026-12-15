# Comece aqui (do zero)

🇺🇸 [English](START-HERE.md) · 🇧🇷 Português

Nunca usou nada disso? Este é o caminho completo. Leva uns 15 minutos.

## 1. O que é uma "skill"

O Claude é uma IA. Uma **skill** é um manual que ensina o Claude a fazer uma tarefa específica muito bem: editar vídeo, criar site, escrever legenda, revisar segurança... Você instala uma vez e, a partir daí, o Claude usa quando a tarefa pedir.

## 2. Instale o Claude Code

O Claude Code é o Claude que trabalha no seu computador (mexe em arquivos, roda programas). Você precisa de uma assinatura do Claude (Pro ou Max).

- **Mais fácil:** baixe o aplicativo Claude para computador em https://claude.ai/download e abra a aba **Code**.
- **Pelo terminal:**
  - Windows (PowerShell): `irm https://claude.ai/install.ps1 | iex`
  - Mac ou Linux: `curl -fsSL https://claude.ai/install.sh | bash`
  - Depois digite `claude` e faça login.

## 3. Cole um link só

Abra o Claude Code e cole:

```
https://claudestartshere.vercel.app
```

O Claude vai:
1. te fazer 2 ou 3 perguntas (o que você quer fazer, quais skills quer);
2. instalar primeiro o **skill-inspector**, o revisor de segurança da NVIDIA;
3. revisar cada skill antes de instalar e te avisar se alguma for suspeita;
4. no fim, te mostrar o que instalou e sugerir seus primeiros pedidos.

Sempre que ele pedir permissão para algo, leia antes de aceitar.

## 4. Reinicie o Claude e use

Feche e abra o Claude de novo. Agora é só pedir, por exemplo:

- "Crie uma landing page para minha loja de bolos" (usa design-taste-frontend)
- "Assista a este vídeo e me diga os pontos principais: <link>" (usa watch)
- "Deixe este texto menos com cara de IA" (usa humanizer-pt-br)

Para chamar uma skill pelo nome, digite `/` e o nome dela, como `/brainstorming`.

## 5. Antes de ir mais longe

Leia as [lições](LICOES.md): são as regras que evitaram dor de cabeça aqui, como revisar antes de instalar, aprovar etapa por etapa e nunca colar senha no chat.

A lista completa, com a origem de cada skill, está no [catálogo](CATALOGO.md).
