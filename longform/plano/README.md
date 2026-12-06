# Plano semanal

Desde 06/12/2026: **3 vídeos longos por semana (segunda, quarta e sexta, 10:00)**, no formato v2 ([../FORMATO.md](../FORMATO.md)), além dos Shorts e Reels. Segunda é a série Steadfast Letters. (De 04 a 06/12 foi um longo por dia.)

## Quem faz o quê

| Quem | O que faz |
|---|---|
| **Rotina de sábado** | Escreve o plano da semana seguinte (domingo a sábado) neste formato, com 3 longos (seg, qua, sex), e pede **um** ok. Com o ok, marca `"aprovado": true` e produz os Shorts. |
| **Tarefa diária de vídeo longo** (03:17) | Produz o longo do dia seguinte que estiver aprovado aqui (na prática, domingo, terça e quinta). Cada sessão faz um vídeo só. |

Ao montar a semana, distribua formatos, filósofos, títulos e ganchos seguindo [../VARIEDADE.md](../VARIEDADE.md).

Se um vídeo não passar na revisão de qualidade, o dia fica sem vídeo longo (`"status": "pulado"`, com o motivo). Melhor pular um dia do que publicar um vídeo fraco.

## Arquivo `plano/AAAA-MM-DD.json`

O nome do arquivo é o domingo em que a semana começa.

```json
{
  "semana": "2026-12-06",
  "aprovado": false,
  "aprovado_em": null,
  "longos": [
    {
      "data": "2026-12-06",
      "hora": "10:00",
      "video": "v02",
      "titulo": "…",
      "tema": "…",
      "filosofo": "Marcus Aurelius | Seneca | Epictetus",
      "referencia": "canal, vídeo e o que foi adaptado (ver ../REFERENCIAS.md)",
      "gancho": "primeira frase",
      "promessa": "a promessa com loop aberto, seguida do CTA de inscrição",
      "esboco": ["bloco 1 …", "bloco 2 …"],
      "citacoes": ["obra, livro.seção, tradução (domínio público)"],
      "thumbnail": "conceito (busto ou estátua real + até 3 palavras)",
      "status": "planejado"
    }
  ],
  "shorts": [{ "data": "2026-12-06", "hora": "10:00", "id": "…", "gancho": "…" }]
}
```

Valores de `status`: `planejado` → `roteiro` → `narrado` → `renderizado` → `agendado`, ou `pulado`.

Cada passo grava o status e faz commit, para a próxima sessão continuar de onde parou.
