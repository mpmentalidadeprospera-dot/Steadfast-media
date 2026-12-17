# Plano semanal

**3 longos por semana (segunda, quarta e sexta, 10:00)** no padrão Vox × The Steadfast ([../FORMATO.md](../FORMATO.md)), além dos Shorts e Reels. Segunda é a série Steadfast Letters.

## Quem faz o quê (desde 17/12/2026)

| Quem | O que faz |
|---|---|
| **Sábado, 08:36** | Escreve o plano da semana (domingo a sábado), com os 3 roteiros completos, e pede **um** ok ao Everson. Com o ok: marca `"aprovado": true`, grava as 3 narrações, baixa as imagens e produz os Shorts. Passo a passo em [../ROTINA_SABADO.md](../ROTINA_SABADO.md). |
| **Madrugada de segunda, quarta e sexta, 03:17** (repescagem às 07:17) | Produz o filme do dia e põe na fila das 10:00, sem nova confirmação. Passo a passo em [../ROTINA_MADRUGADA.md](../ROTINA_MADRUGADA.md). |

Só o "sim" do Everson muda `"aprovado"`. Se um filme não passar na porteira, o dia fica sem longo (`"status": "pulado"`, com o motivo). Melhor pular do que publicar um vídeo fraco.

## Arquivo `plano/AAAA-MM-DD.json`

O nome é o domingo em que a semana começa. `vox/tools/plan.py` lê e escreve esse arquivo.

```json
{
 "semana": "2026-12-20",
 "aprovado": false,
 "aprovado_em": null,
 "longos": [
  {
   "data": "2026-12-21",
   "hora": "10:00",
   "filme": "f08_the-letter",
   "titulo": "…",
   "titulos_top3": ["…"],
   "busca": "palavra-chave (só no título de busca da semana)",
   "formato": "carta comentada | história real | mito × verdade | …",
   "filosofo": "Marcus Aurelius | Seneca | Epictetus",
   "referencia": "canal, vídeo e o que foi adaptado",
   "simbolo": "o objeto que atravessa o filme",
   "cenas": ["bloco 1: o que se vê, objeto de museu (id do acervo), transição…", "bloco 2: …"],
   "musica": "tom, instrumento da frente e onde entra o acorde maior",
   "citacoes": ["obra, livro.seção, tradução em domínio público, conferida"],
   "thumbnails": ["A …", "B …", "C …"],
   "playlist": ["…"],
   "status": "planejado"
  }
 ],
 "shorts": [{ "data": "2026-12-20", "hora": "10:00", "id": "…", "gancho": "…", "longo": "f08_the-letter" }]
}
```

O roteiro completo do filme fica em `vox/scripts/<filme>.md`. `"aprovado": false` dentro de um item segura só aquele vídeo. `status`: `planejado` → `roteiro` → `narrado` → `cenas` → `renderizado` → `agendado`, ou `pulado`.

Cada passo grava o status e faz commit, para a próxima sessão continuar de onde parou.

## Regras novas a partir do plano de 13/12 (aprovadas pelo Everson em 07/12/2026)

1. **Shorts-ponte: 2 Shorts por longo.** Mesmo tema, gancho e citação do longo, feitos a partir do trecho mais forte dele, sem narração (regra da marca para Shorts), no formato [../../shorts/vox/README.md](../../shorts/vox/README.md) e seguindo [../../shorts/REGRAS_RETENCAO.md](../../shorts/REGRAS_RETENCAO.md). Saem no dia do longo e no dia seguinte. O final fica aberto, e quem fecha é o longo. No plano, cada um leva `"longo": "vNN"`. O "vídeo relacionado" do Short (o link clicável para o longo) só pode ser posto no YouTube Studio, porque a API não tem esse campo. Então a mensagem da semana lista para o Everson quais Shorts apontam para qual longo, cerca de 30 s cada. A rotina de sábado propõe se esses Shorts substituem reps da The Counter nesses dias ou se somam a elas (+6 Shorts por semana), e o Everson decide no ok do plano. Como medir: views dos longos que vêm dos Shorts (coluna "De onde vêm" do `engine/data/RELATORIO.md`).
2. **Um título de busca por semana.** Um dos 3 longos tem título que responde a algo que as pessoas pesquisam, como "How to Stop Missing Someone…" da Stoic Saga (14,2 vezes a mediana do canal) e "How to Know When to Walk Away" (8,1 vezes). Use as páginas grátis do vidiq.com e do outlierkit.com, ou o vidIQ dentro do orçamento da semana em `../REFERENCIAS.md`. A palavra-chave entra nos primeiros 40 caracteres do título, nas 2 primeiras linhas da descrição, num título de capítulo e nas tags. No plano, o item leva `"busca": "<palavra-chave>"`. Como medir: views vindas da busca nos 30 dias seguintes.
3. **Temas prontos para refazer no padrão novo** (o roteiro serve de base, a voz e o visual não): v04b (solidão, Carta 10), v05c (o mito do estoico frio) e v07 (pensar demais à noite, Carta 13).
