"""O pyproject não deixa o PyPI decidir o nome de um pacote interno.

``quantilica-analytics`` só existe no índice Quantilica; com o PyPI na frente,
quem registrar esse nome lá vence a resolução (confusão de dependências). Uma
fonte ``{ index = ... }`` em ``[tool.uv.sources]`` resolveria, mas o uv a recusa
quando o pacote é membro do workspace da raiz: por isso a ordem dos índices é a
proteção.
"""

from __future__ import annotations

import tomllib
from pathlib import Path

PYPROJECT = Path(__file__).resolve().parent.parent / "pyproject.toml"


def _uv() -> dict:
    return tomllib.loads(PYPROJECT.read_text(encoding="utf-8"))["tool"]["uv"]


def test_indice_quantilica_vem_antes_do_pypi():
    nomes = [i["name"] for i in _uv()["index"]]
    assert nomes.index("quantilica") < nomes.index("pypi")


def test_sem_fonte_de_indice_que_o_workspace_recusa():
    fontes = _uv().get("sources", {})
    assert not [n for n, f in fontes.items() if "index" in f]
    assert not [i for i in _uv()["index"] if i.get("explicit")]
