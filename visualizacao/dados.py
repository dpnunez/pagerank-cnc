"""Lê os NPZ e envia ao navegador o grafo completo, com pontuações da rede completa."""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pagerank import carregar_adjacencia, montar_sistema, resolver_sistema, residuo_original

PASTA_DADOS = Path(__file__).resolve().parents[1] / "dados"
NOMES_DESTAQUES = ("Wikipedia", "YouTube", "Google", "GitHub", "Stack Overflow",
                   "Reddit", "Amazon", "Instagram", "LinkedIn", "Netflix")


def preparar_rede(arquivo, titulo):
    adjacencia = carregar_adjacencia(arquivo)
    modelo = montar_sistema(adjacencia)
    resultado = resolver_sistema(modelo, "Gauss-Seidel")
    if not resultado["convergiu"]:
        raise RuntimeError(f"{titulo}: {resultado['motivo']}.")
    z = resultado["z"]
    if np.any(z < 0) or not np.isclose(z.sum(), 1) or residuo_original(modelo, z) > 1e-9:
        raise RuntimeError(f"{titulo}: a verificação das pontuações falhou.")
    n = adjacencia.shape[0]
    exemplo_popular = Path(arquivo).name == "exemplo-200-paginas-1000-links.npz"
    indices = np.arange(n)
    links = adjacencia.tocoo()
    recebidos = np.asarray(adjacencia.sum(axis=0)).ravel()
    saidas = np.asarray(adjacencia.sum(axis=1)).ravel()
    return {
        "titulo": titulo, "paginas": n, "links": adjacencia.nnz,
        "descricao": ("Rede fictícia: 10 sites conhecidos concentram 60% dos links."
                      if exemplo_popular else ""),
        "alpha": modelo["alpha"], "metodo": "Gauss-Seidel",
        "iteracoes": resultado["iteracoes"],
        "residuo": resultado["historico"][-1]["residuo_1"],
        "nos": [{"id": str(i), "nome": (NOMES_DESTAQUES[i] if exemplo_popular and i < 10
                                        else f"Página {chr(65+i)}" if n == 5 else f"Página {i}"),
                 "destaque": bool(exemplo_popular and i < 10),
                 "pontuacao": float(z[i]), "recebidos": int(recebidos[i]),
                 "saidas": int(saidas[i])} for i in indices],
        "arestas": [[str(indices[i]), str(indices[j])]
                    for i, j in zip(links.row, links.col)],
    }


if __name__ == "__main__":
    redes = [preparar_rede(PASTA_DADOS / nome, titulo) for nome, titulo in (
        ("exemplo-cinco-paginas.npz", "Rede original"),
        ("exemplo-cinco-paginas-com-link-c-b.npz", "Com C → B"),
        ("exemplo-200-paginas-1000-links.npz", "200 páginas · 1.000 links"),
    )]
    print(json.dumps(redes, allow_nan=False))
