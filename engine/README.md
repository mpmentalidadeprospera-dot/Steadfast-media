# Motor do Steadfast

Publica os reels do @thesteadfast.co no **Instagram** e no **YouTube Shorts** direto pelas APIs oficiais,
sem limite mensal, e junta as métricas das **três redes** (TikTok incluso, via Metricool) num lugar só.
Tudo roda no GitHub Actions: não depende de PC ligado nem de sessão do Claude aberta.

```
Claude (semanal)                       GitHub Actions (sozinho)
─────────────────                      ─────────────────────────────────────────────
vídeos  → branch media  ──Pages──►     a cada 30 min: publica o que venceu (IG + YT)
fila    → engine/queue/*.json          todo dia 06:23: coleta métricas IG + YT
TikTok  → Metricool (até 20/mês)       toda segunda: renova o token do Instagram
métricas TikTok → engine/data/tiktok   todo sábado: apaga vídeos já publicados
```

## Onde fica cada coisa

| Lugar | O que é | Quem escreve |
|---|---|---|
| branch `media` | os vídeos, servidos pelo GitHub Pages em `https://mpmentalidadeprospera-dot.github.io/Steadfast-media/<caminho>` | Claude |
| `engine/queue/<id>.json` | o que publicar, quando e com qual legenda | Claude |
| `engine/state/posts/<id>.json` | o que aconteceu em cada rede (id do post, link, erros) | só o motor |
| `engine/data/instagram/`, `engine/data/youtube/` | métricas brutas das APIs | só o motor |
| `engine/data/tiktok/posts.json` | métricas do TikTok lidas do Metricool | Claude |
| `engine/data/unified/posts.csv` | **a tabela única**: um post por linha, as três redes, mesmas colunas | só o motor |
| `engine/data/RELATORIO.md` | resumo legível (seguidores, médias, top 10) | só o motor |
| `engine/data/history/AAAA/MM-DD.json` | foto diária das métricas de cada post (curva de crescimento) | só o motor |

## Workflows (aba Actions)

Todas as rotinas agendadas ficam num arquivo só, `.github/workflows/motor.yml` (workflow **Motor**):

| Rotina (job) | Quando | O que faz |
|---|---|---|
| `publicar` | a cada 30 min (:07 e :37) | publica no IG e no YT os posts da fila cujo horário chegou |
| `metricas` | todo dia 06:23 + quando `engine/data/tiktok/` muda | coleta IG + YT, junta com TikTok, gera a tabela única e o relatório |
| `token` | segundas 09:41 | renova o token do Instagram (vale 60 dias) e salva no secret |
| `limpeza` | sábados 03:13 | apaga da branch media os vídeos já publicados há 10+ dias |

Dá para rodar qualquer uma na mão: Actions → Motor → Run workflow → escolher a tarefa.
Fora do Motor: **Verificar configuração** (manual, mostra ✅/❌, não publica nada) e **Validar fila** (quando a fila muda).

**Regra do relógio:** o GitHub só dispara agendamentos para uma conta de pessoa ativa, a última que editou as
linhas `cron` do `motor.yml`. Se essas linhas forem editadas por bot ou app (como num push do Claude), os
agendamentos param. Depois de qualquer mudança nas linhas `cron`, alguém da conta edita uma delas no github.com
(passo 7 do guia: trocar `7,37` por `8,38`, ou o contrário). O *Verificar configuração* avisa se o relógio parou.
**Claude: não mexa nas linhas `cron` sem pedir esse passo ao Everson.**

O GitHub pode atrasar execuções agendadas em alguns minutos (às vezes mais em horário de pico). Por isso o post sai
entre o horário marcado e ~40 min depois.

## Rotina semanal do Claude

Shorts e Reels: sábado, depois do ok do Everson no plano ([../longform/ROTINA_SABADO.md](../longform/ROTINA_SABADO.md)). Vídeos longos: de madrugada, no próprio dia (segunda, quarta e sexta), sem nova confirmação ([../longform/ROTINA_MADRUGADA.md](../longform/ROTINA_MADRUGADA.md)). Os passos abaixo valem para os dois.

1. **Clonar** (raso):
   ```bash
   git clone --depth 1 https://github.com/mpmentalidadeprospera-dot/steadfast-media steadfast-main
   git clone --depth 1 --branch media --single-branch https://github.com/mpmentalidadeprospera-dot/steadfast-media steadfast-media-branch
   ```
2. **Vídeos** → `steadfast-media-branch/AAAA-MM/<id>.mp4` (H.264 + AAC 48 kHz, 1080×1920, 3–90 s, < 100 MB).
   Commit e push na branch `media` **primeiro**, antes de tudo. Se o push for recusado (a limpeza de sábado
   reescreve a branch), clone de novo e repita. O Pages leva de 1 a 3 min para pôr os vídeos no ar; a sessão do
   Claude não alcança `github.io` pelo terminal, então faça os passos 3 e 5 enquanto isso e agende o TikTok por último.
   Se um vídeo ainda não estiver no ar na hora de publicar, o motor tenta de novo na rodada seguinte.
3. **Fila** → um `engine/queue/<id>.json` por post (formato abaixo). Rode
   `python3 engine/validate_queue.py --media-dir ../steadfast-media-branch` e só faça push se der tudo ✅.
4. **TikTok** → agende no Metricool (`createScheduledPost`, só a rede `tiktok`) com a mesma URL do Pages.
   O plano grátis publica **20 posts por mês** (conta por rede publicada; o contador zera dia 1).
   Antes de agendar, confira quantos já foram usados no mês. Anote no `tiktok` do arquivo da fila:
   `"scheduled_at": "..."`.
5. **Métricas do TikTok** → leia no Metricool (`getAnalyticsDataByMetrics`, campos `TKPO02,03,05,06,07,08,09,10,11,13,14,15,16,17,20,21`)
   e grave `engine/data/tiktok/posts.json` (formato abaixo). Se tiver o número de seguidores do TikTok, grave também
   `engine/data/tiktok/followers_daily.json` (`{"2026-12-07": {"followers": 123}}`). O push dispara a junção sozinho.
6. **Analisar** → `engine/data/unified/posts.csv` + `engine/data/RELATORIO.md` (puxe o `main` antes). Para ver a
   tabela atualizada na hora, sem esperar o GitHub: `python3 engine/collect_metrics.py --unify` (não faça commit dos
   arquivos gerados; o motor gera e salva os dele).

**Nunca** edite `engine/state/` à mão, exceto para pedir uma nova tentativa (abaixo).

## Formato do arquivo da fila

`engine/queue/2026-12-01_reel27_light-spear.json` (o nome do arquivo tem que ser igual ao `id`):

```json
{
  "id": "2026-12-01_reel27_light-spear",
  "video": "2026-12/2026-12-01_reel27_light-spear.mp4",
  "duration_s": 22,
  "publish_at": "2026-12-01T19:07:00-03:00",
  "theme": "discipline",
  "format": "light-painting",
  "hook": "You're not tired. You're undisciplined.",
  "instagram": {
    "caption": "Texto da legenda...\n\nSend this to the one who came to mind.",
    "share_to_feed": true,
    "thumb_offset_ms": 0,
    "trial": null
  },
  "youtube": {
    "title": "You're not tired. You're undisciplined.",
    "description": "Texto...\n\n#stoicism #discipline",
    "tags": ["stoicism", "discipline", "marcus aurelius"],
    "category_id": "27"
  },
  "tiktok": { "via": "metricool", "scheduled_at": null }
}
```

| Campo | Obrigatório | Notas |
|---|---|---|
| `id` | sim | minúsculas, números, `-`, `_`, `.`; igual ao nome do arquivo |
| `video` | sim | caminho dentro da branch `media` |
| `publish_at` | sim | ISO 8601 **com fuso** (`-03:00`) |
| `duration_s` | recomendado | usado para calcular retenção no Instagram |
| `theme`, `format`, `hook` | recomendado | viram colunas na tabela única: é assim que se descobre qual tema/formato/gancho funciona |
| `instagram.caption` | — | até 2.200 caracteres; sem hashtags (regra da marca) |
| `instagram.trial` | — | `"SS_PERFORMANCE"` ou `"MANUAL"` publica como **reel de teste** (só para não seguidores primeiro) |
| `instagram.thumb_offset_ms` | — | quadro da capa, em milissegundos |
| `youtube.title` | sim, se YT | até 100 caracteres, sem `<` `>` |
| `youtube.category_id` | — | `"27"` Educação (padrão) |
| `youtube.kind` | — | `"long"` para vídeo longo (horizontal, até 60 min, link `watch?v=`); padrão `"short"` |
| `youtube.thumbnail` | — | caminho `.jpg`/`.png` na branch media (1280×720, até 2 MB). Se o YouTube recusar, o vídeo sobe mesmo assim e abre uma issue |
| `youtube.playlist` | — | nome da playlist, ou lista de nomes (até 150 caracteres cada). O motor acha a playlist pelo nome ou cria uma pública, e põe o vídeo nela. Precisa do escopo `youtube` no token; sem ele o vídeo sobe igual e o aviso fica no estado |
| `"enabled": false` | — | em qualquer rede, desliga só aquela rede para este post |

## Formato do `engine/data/tiktok/posts.json`

```json
{
  "collected_at": "2026-12-07T10:00:00-03:00",
  "posts": [
    {
      "post_key": "2026-12-01_reel27_light-spear",
      "id": "7451234567890",
      "url": "https://www.tiktok.com/@thesteadfast.co/video/7451234567890",
      "published_local": "2026-12-01 19:30",
      "description": "...",
      "duration_s": 22,
      "views": 2000, "reach": 1800, "likes": 100, "comments": 3, "shares": 30,
      "full_video_watched_rate": 0.21,
      "avg_watch_s": 9.5,
      "traffic": {"for_you": 0.92, "follow": 0.02, "profile": 0.03, "search": 0.01}
    }
  ]
}
```

`post_key` liga o vídeo do TikTok ao mesmo post no Instagram e no YouTube (use o `id` da fila).

## As métricas da tabela única

| Coluna | Instagram | YouTube | TikTok |
|---|---|---|---|
| `views` | views | views | views |
| `hook_pct` — segurou nos primeiros segundos | 100 − `reels_skip_rate` | `engagedViews` ÷ `views` | — |
| `watch_pct` — quanto do vídeo foi visto | tempo médio ÷ duração | `averageViewPercentage` | tempo médio ÷ duração |
| `full_watch_pct` | — | — | `fullVideoWatchedRate` |
| `share_pct`, `save_pct` | compart./salv. por 100 views | compart. por 100 views | compart. por 100 views |
| `engagement_pct` | (curtidas+coment.+compart.+salv.) ÷ views | idem sem salvamentos | idem sem salvamentos |
| `followers_gained` | — (a API não dá por reel) | inscritos ganhos − perdidos | — |

Extras guardados nos arquivos brutos: curva de retenção de cada Short (`youtube/retention/<id>.json`), fontes de
tráfego por Short, views de seguidores × não seguidores no Instagram (`instagram/account_daily.json`,
chaves `views__follower` e `views__non_follower`; só aparece com 100+ seguidores).

O Instagram e o YouTube atrasam algumas métricas em 24–72 h. Olhe um post com pelo menos 3 dias para tirar conclusão.

## Quando algo dá errado

O motor abre um **aviso (issue)** no repositório quando um post falha ou um token para de funcionar, e o GitHub manda
e-mail. Cada rede é independente: se o Instagram falhar, o YouTube sai mesmo assim.

- **Pausar tudo:** crie o arquivo `engine/PAUSE`. Apague para voltar.
- **Tentar de novo um post que falhou:** apague `engine/state/posts/<id>.json` (se ele já saiu numa rede, apague só o
  bloco da rede que falhou, senão ele sai duplicado).
- **Erro temporário** (limite, rede fora do ar): o motor tenta até 4 vezes, uma por rodada.
- **Token recusado:** o post fica esperando na fila; não gasta tentativas. Refaça o token e rode *Verificar configuração*.
- **Testar sem publicar:** `python3 engine/publish.py --dry-run` (precisa dos secrets no ambiente).

## Relógio do motor

A agenda do próprio GitHub (`schedule` no motor.yml) se mostrou irregular neste repositório: em 03/12/2026 rodou 2 vezes num dia em vez de ~48, com até 2h23 de atraso. Por isso o relógio principal é **externo**: três despertadores no cron-job.org (conta do Everson) chamam `POST /repos/mpmentalidadeprospera-dot/Steadfast-media/actions/workflows/motor.yml/dispatches` com uma chave fine-grained `relogio-motor` que só tem *Actions: read and write* neste repositório:

| Despertador | Quando (America/Sao_Paulo) | Corpo |
|---|---|---|
| Motor - publicar | `7,37 * * * *` | `{"ref":"main","inputs":{"tarefa":"publicar"}}` |
| Motor - metricas | todo dia 06:23 | `{"ref":"main","inputs":{"tarefa":"metricas"}}` |
| Motor - limpeza | `13 3 * * 6` | `{"ref":"main","inputs":{"tarefa":"limpeza"}}` |

Cabeçalhos: `Authorization: Bearer <chave>`, `Accept: application/vnd.github+json`, `X-GitHub-Api-Version: 2022-11-28` (essa versão sai do ar em 10/03/2028; trocar antes), `Content-Type: application/json`. A agenda do GitHub continua no motor.yml como reserva; rodar duas vezes não duplica post (concorrência + trava de duplicado). O `check_setup` dá ✅ no relógio se o motor rodou nos últimos 90 min, por qualquer um dos dois.

## Instagram: dois modos de acesso

O motor escolhe o modo pelo começo do `IG_ACCESS_TOKEN`:

- **Unified login** (chave começa com `EAA`): é o único modo para apps da Meta criados desde o fim de out/2026. A chave é de usuário do sistema do portfólio empresarial e **não vence**. As chamadas vão para `graph.facebook.com` com o número da conta em `IG_USER_ID`. O job de renovação só confere se a chave ainda funciona, e o `GH_SECRETS_PAT` não é necessário.
- **Instagram login** (chave começa com `IG`): o modo antigo. A chave vale 60 dias e é renovada toda segunda via `GH_SECRETS_PAT`. As chamadas vão para `graph.instagram.com`.

`IG_LOGIN_MODE=unified|instagram` força o modo, se um dia precisar.

## Limites que importam

- Instagram: 100 posts por API a cada 24 h; vídeo até 300 MB; reels de 3 s a 15 min.
- YouTube: 100 envios por dia por projeto; Shorts até 3 min.
- TikTok via Metricool grátis: 20 posts publicados por mês.
- GitHub Pages: site até 1 GB (a limpeza de sábado mantém bem abaixo disso).

## Testes

```bash
pip install -r engine/requirements.txt pytest responses
cd engine && python3 -m pytest -q tests
```
