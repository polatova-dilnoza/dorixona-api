"""Dorixona narx siyosati: QQS, chegirma va retsept talabi (sof funksiyalar — unit testlar uchun)."""

QQS_FOIZ = 12
MAKS_CHEGIRMA = 30


def sotuv_narxi(tannarx: int, ustama_foiz: int = 20, chegirma_foiz: int = 0) -> int:
    """Tannarxga ustama va QQS qo'shib, chegirmani ayiradi. Natija 100 so'mgacha yaxlitlanadi."""
    if tannarx <= 0:
        raise ValueError("tannarx musbat bo'lishi kerak")
    if not 0 <= chegirma_foiz <= MAKS_CHEGIRMA:
        raise ValueError(f"chegirma 0..{MAKS_CHEGIRMA}% oralig'ida bo'lishi kerak")
    narx = tannarx * (100 + ustama_foiz) / 100
    narx = narx * (100 + QQS_FOIZ) / 100
    narx = narx * (100 - chegirma_foiz) / 100
    return int(round(narx / 100) * 100)


def retsept_kerakmi(guruh: str) -> bool:
    """Antibiotik va kuchli ta'sir qiluvchi dorilar faqat retsept bilan sotiladi."""
    return guruh.lower() in {"antibiotik", "psixotrop", "gormonal"}
