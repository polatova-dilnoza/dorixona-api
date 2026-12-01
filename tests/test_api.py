"""Integratsion testlar: haqiqiy PostgreSQL bilan (CI da services konteyneri)."""


def test_health(mijoz):
    r = mijoz.get("/health")
    assert r.status_code == 200
    assert r.json()["holat"] == "ok"


def test_dorilar_royxati(mijoz):
    d = mijoz.get("/api/dorilar").json()
    assert len(d) == 3
    assert d[0]["narx"] == 6000
    assert d[1]["retsept"] is True


def test_sotuv_qoldiqni_kamaytiradi(mijoz):
    r = mijoz.post("/api/sotuv", json={"dori_id": 1, "soni": 3})
    assert r.status_code == 201
    assert r.json() == {"dori": "Paratsetamol 500 mg", "soni": 3, "summa": 18000, "qoldiq": 47}


def test_antibiotik_retseptsiz_sotilmaydi(mijoz):
    r = mijoz.post("/api/sotuv", json={"dori_id": 2, "soni": 1})
    assert r.status_code == 422
    r = mijoz.post("/api/sotuv", json={"dori_id": 2, "soni": 1, "retsept_raqami": "R-1003"})
    assert r.status_code == 201


def test_omborda_yetmasa_409(mijoz):
    assert mijoz.post("/api/sotuv", json={"dori_id": 3, "soni": 5}).status_code == 409


def test_notogri_sorovlar(mijoz):
    assert mijoz.post("/api/sotuv", json={"dori_id": 99, "soni": 1}).status_code == 404
    assert mijoz.post("/api/sotuv", json={"dori_id": 1, "soni": 0}).status_code == 422
