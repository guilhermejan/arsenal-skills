# Lições: o que funcionou

🇺🇸 [English](LESSONS.md) · 🇧🇷 Português

Só os acertos, depois de muita tentativa. Valem para quem está começando e para quem já usa todo dia.

## Segurança

1. **Revise toda skill antes de instalar.** Use a `skill-inspector` (NVIDIA). Uma skill pode mandar o Claude rodar programas, enviar arquivos para fora ou pedir permissões demais. Popular não quer dizer seguro.
2. **Senha, chave de API e token nunca vão no chat** nem em arquivo de anotação. Guarde em variável de ambiente ou no gerenciador de senhas.
3. **Desconfie de skill que roda código sem você ver** ou abre porta na sua máquina. Se o próprio README fala em "executar código arbitrário", só use sabendo o risco.
4. Leia a **licença** antes de usar algo em trabalho pago: algumas só permitem uso não comercial, outras exigem crédito ou avisar que o conteúdo foi feito por IA.

## Jeito de trabalhar com o Claude

5. **Uma etapa por vez, com aprovação.** Ex.: num vídeo, roteiro → voz → efeitos → animação. Nada avança sem você dizer "ok". Refazer uma etapa custa pouco; refazer tudo custa muito.
6. **Peça para ele conferir antes de dizer que terminou** (skill `verification-before-completion`). "Pronto" tem que vir com prova: print, teste, link funcionando.
7. **Quando algo quebra, primeiro a causa** (skill `systematic-debugging`). Sair trocando coisas aleatoriamente piora.
8. **Antes de criar algo novo, organize a ideia** (skill `brainstorming`). 5 minutos de perguntas economizam horas.
9. **Seja específico.** "Faz um site" dá um site genérico. "Landing page para minha confeitaria em SP, tom acolhedor, botão para o WhatsApp" dá o que você quer.
10. **Corrija o Claude na hora e peça para ele lembrar.** Ele guarda preferências na memória e para de repetir o erro.

## Memória e organização

11. **Tenha um "cérebro": Obsidian + Graphify.** O **Obsidian** (gratuito) guarda as anotações: decisões, ideias e o que deu certo. O **Graphify** (skill `graphify`) monta um mapa que liga essas notas, seus projetos e o código. Antes de começar qualquer tarefa, o Claude consulta os dois, em vez de você explicar tudo de novo. Passo a passo em [CEREBRO.md](CEREBRO.md).
12. **Em projetos com código, use Git e uma branch por mudança.** Nunca mexa direto na `main`: se der errado, é só descartar a branch.
13. **Guarde o que funcionou para reaproveitar** (efeitos, scripts, modelos de texto). Da próxima vez, o Claude começa dali.

## Dinheiro e ferramentas

14. **Prefira ferramentas gratuitas e locais quando elas são boas.** Exemplo: transcrever áudio com `faster-whisper` no seu computador, em vez de pagar por minuto.
15. **Antes de gerar algo pago (imagem, vídeo, voz), confira os créditos e peça orçamento.** Nunca repita uma geração paga só porque demorou: ela pode ter funcionado e cobrado duas vezes.
16. **Publicar é decisão sua.** Peça para o Claude preparar e te mostrar; postar, enviar e publicar só com o seu sim.
