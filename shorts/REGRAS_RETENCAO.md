# Regras de retenção dos Shorts e Reels (base da produção desde 05/12/2026)

Pedido do Everson (05/12/2026): os números estão longe do que é preciso para sair da "primeira bolha", então estas regras passam a ser a base de toda produção de vídeo curto (Shorts, Reels, TikTok). Elas valem junto com o resto (marca, regra de leitura, Regra Zero). Quando houver conflito, siga estas regras e avise o Everson do conflito.

## Onde estamos e aonde ir

Medido nos melhores Shorts (de 800 a 1.200 views). O motor mostra esses números no `engine/data/RELATORIO.md` desde 06/12.

| Métrica (nome dos criadores) | No relatório | Nós (até 05/12) | Referência |
|---|---|---|---|
| HCR: fica depois de 1–2 s | Gancho | 51–54% | 70%+ |
| VTR: chega ao fim | Chegam ao fim | 12–17% | 65%+ |
| RPR: revê o começo | Reveem | 13–17% | 15–25% |
| CTR do perfil: vai ao perfil ou se inscreve | Inscritos ganhos | 0–3 por mil views | (subir) |

As referências são de mercado, não números oficiais das plataformas. Servem para medir a distância, toda semana.

## As 7 regras e como viram produção no nosso formato (sem voz, caneta de luz)

1. **Começar com uma frase impossível de ignorar.** O gancho é a primeira coisa no quadro 0 e já é a pancada: número, cena e incômodo, sem preparo ("Alone for 4 hours. 41 phone checks."). Teste: se as duas primeiras palavras saem sem perder o sentido, corte.
2. **Visual chocante em 0,2 s.** Até 0,2 s, algo grande muda na tela: o contador vira, uma luz acende, um objeto cai. Nada de tela parada ou de caneta desenhando no escuro no começo. A cena já está desenhada e clara no quadro 0. Até 05/12 os Reps abriam com 3 s parados; nas Reps 08–13 o contador agora vira em 0,25 s e a contagem corre embaixo do gancho.
3. **"Falar rápido sem explicação" vira texto rápido sem explicação.** Nenhuma frase de contexto, nenhum "Here's why". Cada bloco tem no máximo 6 a 8 palavras e entra direto. A regra de leitura continua (0,5 s + 0,27 s por palavra): para ganhar ritmo, corte palavras, não tempo de leitura.
4. **Terminar com final aberto.** O vídeo não fecha a história. A última imagem deixa uma pergunta (o contador recomeça, a porta que ele não abre, "And yours?") e emenda no quadro 0.
5. **Não concluir tudo.** A moral não é explicada na tela. A citação pode aparecer, mas a lição completa fica na legenda e nos comentários. Nada de cartão final de conclusão.
6. **Ritmo acelerado.** Algo muda a cada 1,5–2 s (virada, número, luz, corte de câmera). Duração de 12 a 18 s.
7. **Repetição visual (padrões).** Dentro do vídeo, um padrão que se repete e prende o olho: o número virando, a mesma luz piscando a cada contagem. Entre vídeos, a assinatura da série (rótulo, contador dourado, o mesmo homem), para o público reconhecer de cara. A Regra Zero continua valendo para o mundo, a história, as transições e o som de cada vídeo.

## O que mata um Short (evitar sempre)

Também pedido do Everson, em 05/12. Ao lado de cada item está como ficamos e como verificar. `python3 shorts/check_start.py final.mp4` mede os três primeiros itens.

| Mata o Short | No nosso formato | Verificação |
|---|---|---|
| Tela preta no início | O fundo preto da caneta lê como tela preta: o quadro 0 das Reps tinha brilho médio de 14/255. Desde 05/12 o encode final leva `hqdn3d=3:2:4:4,curves=all='0/0.02 0.08/0.14 0.3/0.45 1/1'`, que acende a sala sem lavar o preto, e a cena precisa estar desenhada e clara no quadro 0 | brilho do quadro 0 ≥ 22/255 |
| Silêncio no primeiro segundo | O drone entrava em 1,5 s e o primeiro segundo ficava ~13 dB abaixo do resto. Agora tem um impacto (tambor, sino e varredura) no quadro 0, fechando o crescendo do fim do loop | 1º segundo não mais baixo que a média |
| Começar com logo | O rótulo "THE COUNTER · REP NN" é pequeno e fica junto do gancho. Nunca abrir com logo ou vinheta | — |
| Falar devagar | Sem voz: o equivalente é texto lento ou longo. Blocos de até 8 palavras, e nada de texto entrando letra por letra no começo | — |
| Legendagem ruim | Texto grande, alto contraste, dentro da zona segura, nunca sobre um objeto aceso | `qc_frames.py` |
| Vídeo com "cara de vídeo normal" | Formato vertical nativo, sem tarja, nada de reaproveitar o vídeo horizontal recortado | — |
| Contexto demais antes do impacto | O gancho é o impacto: número e cena no quadro 0, sem frase de preparo | quadro 0 tem o gancho inteiro |

## Checklist antes de renderizar

- Prévia nos quadros 0 s, 0,2 s, 1 s e 2 s: já há movimento, a cena está clara e o gancho está inteiro?
- Há uma troca visível pelo menos a cada 2 s, do começo ao fim?
- A última imagem deixa uma pergunta e emenda no quadro 0?
- Nenhum bloco de texto passa de 8 palavras? A moral ficou fora da tela?
- A duração está entre 12 e 18 s?
- `shorts/check_start.py` passou (quadro 0 claro, som desde o primeiro quadro, movimento até 1 s)?

## Nos vídeos longos (adaptação)

- A primeira frase do vídeo já é o gancho: nada de "In this video" antes dele.
- Algo visual muda nos primeiros 0,2 s.
- Algo novo na tela a cada 4–6 s (o `--check` já avisa acima de 6 s).
- Laços abertos ao longo do vídeo, e um final que puxa o próximo vídeo sem fechar tudo.
