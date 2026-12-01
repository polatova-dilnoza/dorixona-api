"""Dorixona API (FastAPI + PostgreSQL). Po'latova Dilnoza, 8-mustaqil ish."""

import os

import psycopg
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.narx import retsept_kerakmi, sotuv_narxi

VERSIYA = os.getenv("VERSIYA", "dev")
DSN = os.getenv("DATABASE_URL", "postgresql://dorixona:dorixona@localhost:5432/dorixona")

app = FastAPI(title="Dorixona API", version=VERSIYA)


def ulanish():
    return psycopg.connect(DSN, autocommit=True)


class Sotuv(BaseModel):
    dori_id: int
    soni: int = Field(gt=0, le=100)
    retsept_raqami: str | None = None


@app.get("/health")
def health():
    with ulanish() as c:
        c.execute("SELECT 1")
    return {"holat": "ok", "versiya": VERSIYA}


@app.get("/api/dorilar")
def dorilar():
    with ulanish() as c:
        rows = c.execute("SELECT id, nomi, guruh, tannarx, qoldiq FROM dorilar ORDER BY id").fetchall()
    return [
        {
            "id": r[0],
            "nomi": r[1],
            "guruh": r[2],
            "narx": sotuv_narxi(r[3]),
            "qoldiq": r[4],
            "retsept": retsept_kerakmi(r[2]),
        }
        for r in rows
    ]


@app.post("/api/sotuv", status_code=201)
def sotuv(s: Sotuv):
    with ulanish() as c:
        dori = c.execute("SELECT nomi, guruh, tannarx FROM dorilar WHERE id = %s", (s.dori_id,)).fetchone()
        if dori is None:
            raise HTTPException(404, "Dori topilmadi")
        if retsept_kerakmi(dori[1]) and not s.retsept_raqami:
            raise HTTPException(422, "Bu dori faqat retsept bilan sotiladi")
        r = c.execute(
            "UPDATE dorilar SET qoldiq = qoldiq - %s WHERE id = %s AND qoldiq >= %s RETURNING qoldiq",
            (s.soni, s.dori_id, s.soni),
        ).fetchone()
        if r is None:
            raise HTTPException(409, "Omborda yetarli dori yo'q")
        summa = sotuv_narxi(dori[2]) * s.soni
        c.execute("INSERT INTO sotuvlar (dori_id, soni, summa) VALUES (%s, %s, %s)", (s.dori_id, s.soni, summa))
    return {"dori": dori[0], "soni": s.soni, "summa": summa, "qoldiq": r[0]}
