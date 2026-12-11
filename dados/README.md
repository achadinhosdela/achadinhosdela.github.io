# Pasta de sincronização Claude + ChatGPT

| Arquivo | Dono | Para que serve |
|---|---|---|
| ../produtos.json | ChatGPT (após a transferência) | Banco único de produtos do site e das redes |
| em-alta.json | ChatGPT | Novas ofertas do dia, mais vendidos, em alta, ofertas do dia, expiradas (números de produtos.json) |
| avisos-para-chatgpt.json | Claude | Problemas encontrados ao publicar (preço, link, indisponível) |
| publicados.json | Claude | Produtos que já saíram no feed (não repetir) e nos Stories |
| agendados.json | Claude | Resumo da fila de publicações |
| status.json | os dois | Dono de cada arquivo, travas e última execução |
| LOG.md | os dois | Histórico de alterações (só acrescentar linhas) |

Regras: só o dono grava cada arquivo; trava de 30 min em status.json antes de gravar; uma linha no LOG.md por execução; nunca colocar senhas, tokens ou cookies neste repositório (ele é público).
