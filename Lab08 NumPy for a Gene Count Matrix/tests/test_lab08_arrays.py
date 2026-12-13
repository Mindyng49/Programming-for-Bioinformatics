import numpy as np
import pytest

from arrays import zscore_rows

def test_zscore_normal_case():
    x = np.array([[1.0, 2.0, 3.0]])
    result = zscore_rows(x)
    expected = np.array([[-1.2247449, 0.0, 1.2247449]])
    assert result == pytest.approx(expected, rel=1e-6)

def test_zscore_non_square_matrix():
    x = np.array([
        [1.0, 2.0, 3.0],
        [4.0, 5.0, 6.0]
    ])
    result = zscore_rows(x)

    assert result.shape == (2, 3)
    assert np.mean(result, axis=1) == pytest.approx([0.0, 0.0])
    assert np.std(result, axis=1) == pytest.approx([1.0, 1.0])

def test_zscore_zero_variance():
    x = np.array([
        [1.0, 2.0, 3.0],
        [5.0, 5.0, 5.0]
    ])
    result = zscore_rows(x)
    assert result[1] == pytest.approx([0.0, 0.0, 0.0])