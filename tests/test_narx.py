import pytest

from app.narx import retsept_kerakmi, sotuv_narxi


@pytest.mark.parametrize(
    ("tannarx", "ustama", "chegirma", "kutilgan"),
    [
        (10000, 20, 0, 13400),  # 10000 * 1.2 * 1.12 = 13440 -> 13400
        (4500, 20, 0, 6000),  # 6048 -> 6000
        (10000, 0, 10, 10100),  # 10000 * 1.12 * 0.9 = 10080 -> 10100
        (10000, 20, 30, 9400),  # maksimal chegirma
    ],
)
def test_sotuv_narxi(tannarx, ustama, chegirma, kutilgan):
    assert sotuv_narxi(tannarx, ustama, chegirma) == kutilgan


@pytest.mark.parametrize("chegirma", [-5, 31, 50])
def test_notogri_chegirma(chegirma):
    with pytest.raises(ValueError, match="chegirma"):
        sotuv_narxi(10000, chegirma_foiz=chegirma)


def test_notogri_tannarx():
    with pytest.raises(ValueError):
        sotuv_narxi(0)


@pytest.mark.parametrize(("guruh", "kerak"), [("Antibiotik", True), ("vitamin", False), ("gormonal", True)])
def test_retsept(guruh, kerak):
    assert retsept_kerakmi(guruh) is kerak
