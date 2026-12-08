# Skills e ferramentas de vídeo conectadas (07/12/2026)

O Everson pediu para conectar os 15 repositórios do post "Turn Claude into a Video Editor" (@aiagently). Cada repositório foi clonado e revisado como dado não confiável antes de entrar: o que ele faz, licença, dependências e instruções suspeitas. Entra aqui só o que é útil para o nosso pipeline (render próprio em Python/skia + ffmpeg, GitHub Actions sem GPU), com as edições anotadas. Sessões do Claude Code neste repositório (inclusive as rotinas agendadas) carregam as skills desta pasta sozinhas.

## O que está conectado

| # | Repositório | Como entrou | Licença | Edições nossas |
|---|---|---|---|---|
| 03 | kajisho5/ffmpeg-skill | skill `ffmpeg-skill` (41 scripts stdlib: corte por palavra, export e checagem de Shorts/Reels/TikTok, loudness) | MIT | gatilho restrito ao pós-render (o original pegava qualquer menção a vídeo); removida a proibição de usar ffmpeg direto, que o nosso render usa. Não rode o `setup` (faz `sudo apt-get`) |
| 06 | agricidaniel/claude-shorts | skill `shorts-from-long` (nossa, a partir da rubrica e do `snap_boundaries.py` deles) | MIT | rubrica: "final satisfatório" virou "loop aberto" (REGRAS_RETENCAO); sem Remotion, sem recorte de rosto, sem `-c copy`; o Short é renderizado de novo em 9:16 |
| 07 | cloudai-x/threejs-skills | skills `threejs-fundamentals`, `-materials`, `-textures`, `-postprocessing`, `-animation` | MIT | nota `threejs-fundamentals/STEADFAST.md` (WebGL sem GPU, sem CDN) |
| 10 | Barty-Bart/motion-graphics | skill `sound-effects` (passe de som medido + 103 efeitos CC0); a mola fechada do `motion.js` foi portada para `longform/render/collage.py` (`spring`, presets) | MIT; sons CC0 | `eval` trocado por `Fraction`; arquivos temporários em pasta própria. A meta dela é -16 LUFS: para o YouTube use a nossa (-14 LUFS, -1,5 dBTP) |
| 14 | heygen-com/hyperframes | skills `hyperframes`, `hyperframes-cli`, `hyperframes-registry`; CLI `hyperframes@0.10.21` | Apache-2.0 | removidos o "usage note" e os pedidos de feedback (telemetria); CLI fixada em 0.10.21 em `plugin-cli.mjs` |
| 01 | yt-dlp/yt-dlp | ferramenta (`pip install "yt-dlp==2026.12.6"`) | Unlicense | uso só para pesquisa: metadados, thumbnails e legendas de outliers (`--skip-download`). Nunca baixar imagem de outros canais para usar nos nossos vídeos |

### HyperFrames: como renderizar aqui
- Sempre com `HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1 HYPERFRAMES_NO_UPDATE_CHECK=1 HYPERFRAMES_NO_AUTO_INSTALL=1`.
- GSAP e three.js servidos de `node_modules` (a rede do ambiente não alcança CDN); nada de Google Fonts remoto.
- Comando que funcionou no ambiente (07/12): `npx hyperframes render --output out.mp4 --quality draft --workers 1 --low-memory-mode --no-browser-gpu`, com o Chrome que ele baixa (não passe o Chromium do Playwright: trava). 5 s a 1080p levaram 81 s (render por software). Serve para planos específicos, como as camadas que se separam em 3D (`registry/components/camera-rig-depth-stack`, `paper-collage-reveal`, `torn-paper-rip`, `per-word-rise`, `spring-pop`); o vídeo inteiro continua no nosso render.
- Tire as tags do renderizador do MP4 final: `ffmpeg -i in.mp4 -map_metadata -1 -c copy out.mp4`.

## O que não entrou, e por quê

| # | Repositório | Motivo |
|---|---|---|
| 02 | openai/whisper | já usamos o faster-whisper (mesmos modelos, ~4x mais rápido em CPU, com tempo por palavra) |
| 04 | ychoi-kr/claude-ffmpeg-skill (o post escreve "ychol-kr") | só uma cola de comandos; os presets 9:16 põem barras pretas e cortam em keyframe. O #03 cobre melhor |
| 05 | kurbaitaev/ghost-editor | feito para rosto falando para a câmera (nosso canal não tem rosto), Mac, Gemini/ElevenLabs/Apify pagos, memes baixados do YouTube (risco de direitos) |
| 08 | Impertio-Studio/Three.js-Claude-Skill-Package | API antiga do three.js e contradiz o #07; o `CLAUDE.md` da raiz manda criar permissões amplas (`Bash(*)`) para "operação autônoma" |
| 09 | iart-ai/motion-skills | é só uma página-índice de 19 pacotes; ideias de transição anotadas (implode, persiana vertical, íris); a "whip pan" desliza de lado (Regra Zero) |
| 11 | mattypark/Motion-graphics-skill | sem licença ("all rights reserved", parece cópia de outro autor) e manda o agente ler arquivos de chaves e mexer na configuração de MCP. Ideias aproveitadas: tempos de tipografia cinética, zonas seguras 9:16, receita de colagem de papel |
| 12, 13 | LPengYang/MotionClone, Bujiazi/MotionClone (cópias idênticas) | código de pesquisa que gera vídeo por IA (contra a regra da marca), exige GPU NVIDIA e não tem licença |
| 15 | zhuyansen/awesome-claude-video-skills | é uma lista (CC0), não uma skill. Pistas para revisar depois: `haiderfarooq3/paper-reel`, `tmoody1973/pasteup`, `prakhar2603/collage-skill`, `pyang5166/gbro-collage-info` (colagem de papel, MIT) |

Para atualizar qualquer uma: clone de novo, revise o diff como dado não confiável e refaça as edições acima.
