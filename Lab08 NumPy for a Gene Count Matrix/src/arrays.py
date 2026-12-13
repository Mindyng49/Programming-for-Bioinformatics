"""Week 9 - NumPy for a genes x samples count matrix."""
import numpy as np


def cpm(counts: np.ndarray) -> np.ndarray:
    """Counts per million, computed per sample (column)."""
    counts = np.asarray(counts, dtype=float)
    totals = counts.sum(axis=0)
    if np.any(totals == 0):
        raise ValueError("A sample has zero total counts")
    return counts / totals * 1e6


def log2p(x: np.ndarray, pseudocount: float = 1.0) -> np.ndarray:
    """log2(x + pseudocount); the pseudocount avoids log2(0)."""
    if np.any(x < 0):
        raise ValueError("x cannot contain negative values")

    if pseudocount <= 0:
        raise ValueError("pseudocount must be positive")

    return np.log2(x + pseudocount)


def zscore_rows(x: np.ndarray) -> np.ndarray:
    """Standardise each row (gene) to mean 0 and standard deviation 1.

    Uses the population standard deviation. Rows with zero variance become 0.0.
    """
    x = np.asarray(x, dtype=float)

    mean = x.mean(axis=1, keepdims=True)
    std = x.std(axis=1, keepdims=True)
    centered = x - mean
    result = np.divide(
    centered,
    std,
    out=np.zeros_like(x),
    where=std != 0
)
    return result


def top_variable(x: np.ndarray, n: int) -> np.ndarray:
    """Indices of the n rows with the highest variance, most variable first."""
    variance = np.var(x, axis=1)
    ranking = np.argsort(-variance, kind="stable")
    return ranking[:n]