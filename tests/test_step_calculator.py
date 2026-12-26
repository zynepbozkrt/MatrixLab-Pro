import pytest

from step_calculator import (
    toplama_adimlari,
    carpma_adimlari,
    devrik_adimlari,
    determinant_adimlari
)


def test_toplama_adimlari():
    matris_a = [[1, 2], [3, 4]]
    matris_b = [[5, 6], [7, 8]]

    sonuc = toplama_adimlari(matris_a, matris_b)

    assert sonuc == [[6, 8], [10, 12]]


def test_carpma_adimlari():
    matris_a = [[1, 2], [3, 4]]
    matris_b = [[5, 6], [7, 8]]

    sonuc = carpma_adimlari(matris_a, matris_b)

    assert sonuc == [[19, 22], [43, 50]]


def test_devrik_adimlari():
    matris = [[1, 2, 3], [4, 5, 6]]

    sonuc = devrik_adimlari(matris)

    assert sonuc == [[1, 4], [2, 5], [3, 6]]


def test_determinant_adimlari():
    matris = [[1, 2], [3, 4]]

    sonuc = determinant_adimlari(matris)

    assert sonuc == -2


def test_determinant_birim_matris():
    matris = [[1, 0], [0, 1]]

    sonuc = determinant_adimlari(matris)

    assert sonuc == 1
