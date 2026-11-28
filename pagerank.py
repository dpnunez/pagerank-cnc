"""Funções numéricas do notebook, disponíveis para a demonstração em JavaScript."""
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.sparse import load_npz
from pyamg.relaxation.relaxation import jacobi, gauss_seidel

METODOS = ("Jacobi", "Gauss-Seidel")

def carregar_adjacencia(caminho):
    caminho = Path(caminho)
    if not caminho.is_file():
        raise FileNotFoundError(
            f"Rede não encontrada: {caminho}. Envie o arquivo .npz e ajuste ARQUIVO."
        )
    try:
        # shortcut: NPZ controlados; validar a rede se aceitar arquivos externos.
        return load_npz(caminho)
    except (ValueError, OSError, KeyError) as erro:
        raise ValueError(f"Não foi possível ler a matriz esparsa de {caminho}.") from erro


def montar_sistema(adjacencia, alpha=0.85, personalizacao=None):
    if not np.isscalar(alpha) or not np.isfinite(alpha) or not 0 < alpha < 1:
        raise ValueError("O amortecimento alpha deve ser finito e estar entre 0 e 1.")
    n = adjacencia.shape[0]
    v = (np.full(n, 1.0 / n, dtype=np.float64) if personalizacao is None
         else np.asarray(personalizacao, dtype=np.float64).copy())
    if (v.shape != (n,) or not np.all(np.isfinite(v)) or np.any(v < 0)
        or not np.isclose(v.sum(), 1.0, rtol=0, atol=1e-14)):
        raise ValueError("A personalização deve ter n valores finitos, não negativos e soma 1.")
    graus_saida = np.asarray(adjacencia.sum(axis=1)).ravel()
    inversos = np.zeros(n, dtype=np.float64)
    np.divide(1.0, graus_saida, out=inversos, where=graus_saida > 0)
    P = (sparse.diags(inversos, format="csr") @ adjacencia).tocsr()
    R = (sparse.eye(n, format="csr", dtype=np.float64) - alpha * P.T).tocsr()
    R.sort_indices()
    return {"P": P, "R": R, "v": v, "sem_saida": graus_saida == 0, "alpha": alpha}

def resolver_sistema(modelo, metodo, tolerancia=1e-10, max_iteracoes=10_000):
    """Resolve somente o sistema PageRank produzido por montar_sistema."""
    if metodo not in METODOS:
        raise ValueError("Use Jacobi ou Gauss-Seidel.")
    if not np.isfinite(tolerancia) or tolerancia <= 0:
        raise ValueError("A tolerância deve ser positiva e finita.")
    if not isinstance(max_iteracoes, int) or max_iteracoes < 0:
        raise ValueError("O limite deve ser inteiro não negativo.")
    R, v = modelo["R"], modelo["v"]
    y = v.copy()
    historico = []
    variacao = np.nan

    for k in range(max_iteracoes + 1):
        residuo = float(np.linalg.norm(R @ y - v, 1))
        if not np.isfinite(residuo):
            raise FloatingPointError(f"{metodo}: resíduo não finito na iteração {k}.")
        convergiu = residuo <= tolerancia
        motivo = "continuar"
        if convergiu:
            motivo = "resíduo ≤ tolerância"
        elif k == max_iteracoes:
            motivo = "limite de iterações"
        historico.append({"k": k, "y": y.copy(), "residuo_1": residuo,
                          "variacao_relativa_inf": variacao, "decisao": motivo})
        if motivo != "continuar":
            break

        anterior = y.copy()
        if metodo == "Jacobi":
            jacobi(R, y, v, iterations=1, omega=1.0)
        else:
            gauss_seidel(R, y, v, iterations=1, sweep="forward", omega=1.0)
        variacao = np.linalg.norm(y - anterior, np.inf) / np.linalg.norm(y, np.inf)

    return {"y": y, "z": y / y.sum() if convergiu else None,
            "historico": historico, "convergiu": convergiu,
            "motivo": motivo, "iteracoes": k}


def residuo_original(modelo, z):
    P, v, d, alpha = (modelo[chave] for chave in ("P", "v", "sem_saida", "alpha"))
    return float(np.linalg.norm(z - alpha * (P.T @ z)
                               - alpha * v * z[d].sum() - (1 - alpha) * v, 1))
