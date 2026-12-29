# edit-ia-pro-installation

Trabalho de edição de vídeo feito com o Claude para o CT FIRE (Imirim, Zona Norte de SP) e projetos ligados a ele.

## O que tem aqui

- `docs/`: pedidos, roteiros e legendas
  - `pedido_maruoka_run.txt`: briefing dos vídeos da Maruoka Run 5K
  - `ctfire_ia_roteiros.md`: roteiros do perfil de IA (@ctfire.ia)
  - `adistock_locucao_nova.txt`: locução da apresentação Adistock
  - `legendas_anuncio_criativos_6mais6.md`: legendas dos 5 criativos da promoção 6 + 6
  - `legendas_seo_roda_inga.md`: legendas SEO da última roda do ano da Ingá Capoeira
- `scripts/base/`: transcrição (faster-whisper) e utilitários de corte
- `scripts/edicoes/`: um script por edição (cortes com ffmpeg, páginas de legenda/motion em HyperFrames, trilhas sintetizadas)

Os vídeos finais não estão no repositório (são grandes e mostram alunos e convidados).

## Como os scripts funcionam

Eles foram escritos para rodar na sessão do Claude Code, com ffmpeg, Python e `npx hyperframes@0.8.231`.
Os caminhos dentro deles apontam para a pasta temporária da sessão onde ficavam os vídeos brutos,
então para reutilizar é preciso trocar esses caminhos.
