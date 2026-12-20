# Workflows de release e sincronização

O fluxo esperado deste monorepositório é:

`feature` → `dev` → `release/*` → `main` → back-merge automático para `dev`

O Release Please mantém uma PR de release aberta contra a branch `main`. Quando essa PR é revisada e mergeada, o Release Please cria a tag `vX.Y.Z` e a correspondente GitHub Release. Em seguida, o workflow de sincronização abre ou atualiza uma PR de back-merge para trazer `main` de volta para `dev`.

## Verificações em pull requests

Os workflows de Maven, Codacy, Trivy e revisão de dependências são executados em PRs direcionadas a `dev` ou `main` sem filtros por caminho, para que as verificações não sejam ignoradas quando a PR altera arquivos fora de `user-service`. Maven, Codacy e Trivy também podem ser iniciados manualmente pelo GitHub Actions.

## Secret necessário

Os workflows de release e sincronização devem usar o secret `RELEASE_TOKEN`, com os seguintes escopos:

- `contents: write`: criar tags, releases e atualizar branches.
- `pull-requests: write`: criar e atualizar pull requests.

`RELEASE_TOKEN` deve ser utilizado em vez de `GITHUB_TOKEN`, pois PRs criadas pelo token padrão não acionam necessariamente os workflows de CI configurados no repositório.

## Merge do back-merge

Ao mesclar a PR criada pelo workflow `Sync main to dev`, selecione **Create a merge commit**. Não use squash: o merge commit preserva o histórico necessário para manter `main` e `dev` sincronizadas.
