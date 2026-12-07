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

## Regras novas a partir do plano de 13/12 (aprovadas pelo Everson em 07/12/2026)

1. **Shorts-ponte: 2 Shorts por longo.** Mesmo tema, gancho e citação do longo, feitos a partir do trecho mais forte dele, sem narração (regra da marca para Shorts) e seguindo [../../shorts/REGRAS_RETENCAO.md](../../shorts/REGRAS_RETENCAO.md). Saem no dia do longo e no dia seguinte. O final fica aberto, e quem fecha é o longo. No plano, cada um leva `"longo": "vNN"`. O "vídeo relacionado" do Short (o link clicável para o longo) só pode ser posto no YouTube Studio, porque a API não tem esse campo. Então a mensagem da semana lista para o Everson quais Shorts apontam para qual longo, cerca de 30 s cada. A rotina de sábado propõe se esses Shorts substituem reps da The Counter nesses dias ou se somam a elas (+6 Shorts por semana), e o Everson decide no ok do plano. Como medir: views dos longos que vêm dos Shorts (coluna "De onde vêm" do `engine/data/RELATORIO.md`).
2. **Um título de busca por semana.** Um dos 3 longos tem título que responde a algo que as pessoas pesquisam, como "How to Stop Missing Someone…" da Stoic Saga (14,2 vezes a mediana do canal) e "How to Know When to Walk Away" (8,1 vezes). Use as páginas grátis do vidiq.com e do outlierkit.com, ou o vidIQ dentro do orçamento da semana em `../REFERENCIAS.md`. A palavra-chave entra nos primeiros 40 caracteres do título, nas 2 primeiras linhas da descrição, num título de capítulo e nas tags. No plano, o item leva `"busca": "<palavra-chave>"`. Como medir: views vindas da busca nos 30 dias seguintes.
3. **Encaixar o #4 refeito (v04b).** Ele ficou sem data, porque não saiu em 07/12. Antes de produzir, ajuste a primeira frase à regra dos 5 s do [../FORMATO.md](../FORMATO.md) ("Seneca had a warning for every man who likes being alone…") e regere só o trecho n1 da narração.

