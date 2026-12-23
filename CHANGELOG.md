# Changelog

Todas as mudanças notáveis deste projeto serão documentadas neste arquivo.

O formato segue [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/),
e este projeto adere ao [Semantic Versioning](https://semver.org/lang/pt-BR/).

## [Não lançado]

### Corrigido
- Dependências: o índice Quantilica passa a vir antes do PyPI no `pyproject`, para que um pacote de terceiros com o nome de `quantilica-analytics` não seja escolhido na resolução. (Substitui a ordem inversa descrita abaixo.)
- `catalog_from_dict` (platform): sem `generated_at` no payload, o catálogo agora recebe o instante atual em vez de `None`. O pyright passa a ser bloqueante no CI (zero erros).
- CI: o pyproject declara o PyPI antes do índice Quantilica (`[[tool.uv.index]]`), e o workflow perde `--index` e `--index-strategy`. Com a estratégia padrão `first-index`, o `uv sync` só consulta o índice para o que não está no PyPI (`quantilica-analytics`) e deixa de receber o 503 intermitente que o GitHub Pages devolve a caminhos inexistentes.

## [0.2.1] - 2026-08-31
### Adicionado
- `__all__` explícito em `quantilica.catalog.dims` (re-exports), configuração `[tool.ruff]` padrão do ecossistema e workflows de CI (test + publish GitHub Releases/índice).
### Corrigido
- Quitação de dívida de lint (E501, I001); `UP042` suprimido em `enums.py` com nota (migrar para `StrEnum` muda `str()` dos membros — fica para um major deliberado).

## [0.1.0] - 2026-06-04

Primeira entrada em formato Keep a Changelog; documenta o estado do pacote nesta
versão.

### Adicionado

- Catálogo de dados unificado e modelo canônico de observação para o ecossistema
  Quantilica.
