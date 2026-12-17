# Madrugada: o filme do dia (segunda, quarta e sexta)

Começa às 03:17 e tem repescagem às 07:17. O vídeo sai às 10:00. **Não peça confirmação: o ok foi dado no sábado, no arquivo do plano.** Um filme só por sessão.

## 0. Há o que fazer?

```
python3 longform/vox/tools/plan.py today
```

- `NADA` → termine com uma linha, sem mensagem.
- `ESPERAR` → outra sessão está produzindo; termine com uma linha.
- `SEM VOZ` → tente gravar pela nuvem (`requests/<filme>.json`, engine `gemini`). Se não der, marque `pulado` com o motivo e avise o Everson.
- `PRODUZIR` → siga. Se o status já passou de `narrado`, continue de onde parou. **Primeiro ato:** `plan.py set <data> cenas`, commit e push; é o aviso de que esta sessão pegou o filme.

A cada etapa: `plan.py set <data> <status>`, commit e push de tudo (código incluído). É assim que a repescagem sabe o que falta e que ninguém faz o mesmo vídeo duas vezes. Repita pelo menos a cada 40 minutos, também durante o render: depois de 75 minutos sem sinal, a repescagem assume.

## 1. Preparar (~5 min)

```
longform/vox/tools/setup.sh            # bibliotecas e instrumentos gravados; imprime o VSCO para exportar
```

Leia `vox/README.md`, o roteiro do filme, o roteiro de cenas no plano e **`vox/exile_full.py` por inteiro** (é o nível a alcançar). `vox/kit.py` e `vox/film.py` têm os objetos, as transições e o relógio.

## 2. Imagens

Branch `assets`: `git show origin/assets:img/<id>/image.jpg > /tmp/x.jpg`. Recorte com `tools/cutout.py` e **olhe** cada recorte. Faltou alguma? Workflow "Imagens".

## 3. Cenas (status `cenas`)

- Copie `_modelo.py` para `<filme>.py`. 45 a 65 cenas; objetos e transições diferentes dos 3 filmes anteriores; um símbolo do começo ao fim.
- Reserve a tela final: 12 s com o quadro do próximo vídeo à direita e a marca à esquerda.
- Revise **por bloco**, enquanto escreve: `python3 sheet.py <filme> folha.png <tempos> 4 .25`. Corrija antes de passar ao seguinte.
- `python3 tools/audit.py <filme>`: zero cenas com erro, e toda palavra "fora da cena" explicada.

## 4. Trilha, som e render (status `renderizado`)

- `score(s)` no próprio módulo (ou `<filme>_score.py`), em outro tom e com outra entrada; efeitos com `X.cues()`.
- `VSCO=... tools/finish.sh <filme> <pasta>` em segundo plano (~45 min para 7 min de filme). Ele junta voz, render, trilha, mixagem, encode e porteira. Música fora de 20–30%? Mude o terceiro argumento (padrão 32) e apague `mix.wav` e `final.mp4`.
- Olhe a folha de quadros do filme inteiro, um quadro a cada 2 s. Achou problema? Corrija, apague as partes (`okN`) daquele trecho, `full_v.mp4` e `final.mp4`, e rode de novo.

## 5. Publicar (status `agendado`)

- 3 thumbnails ([TITULOS_E_THUMBS.md](TITULOS_E_THUMBS.md)), conferidas a 320 px.
- Só com `gate.py` em **APROVADO** e a folha revisada: vídeo e thumbnail na branch `media` (`AAAA-MM/<data>_longNN_<nome>`), fila `engine/queue/<id>.json` no modelo de `2026-12-18_long07_the-exile.json`, com título, descrição e playlist do plano e **capítulos com os tempos reais**. `python3 engine/validate_queue.py --media-dir <media>` precisa dar ✅ para o filme.
- Nunca mexa nas linhas `cron` do `motor.yml` nem em `engine/state/`.
- Registre em `VARIEDADE.md` e `TITULOS_E_THUMBS.md`, status `agendado`, commit e push.
- Mensagem curta ao Everson: título, "sai às 10:00", as 3 thumbnails e o arquivo do vídeo. Diga que é só responder "segura" antes das 10:00 se quiser parar.

## Se não der

Passou de 09:30 sem aprovação da porteira, ou algo no roteiro se mostrou errado numa fonte: `pulado`, com o motivo, e avise. Não publique versão incompleta e não troque por vídeo do formato antigo.
