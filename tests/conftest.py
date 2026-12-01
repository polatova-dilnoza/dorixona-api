import os
import pathlib

import psycopg
import pytest
from fastapi.testclient import TestClient

DSN = os.getenv("DATABASE_URL", "postgresql://dorixona:dorixona@localhost:5432/dorixona")


@pytest.fixture()
def mijoz():
    """Har bir test uchun toza baza: jadvallar qayta yaratiladi va namunaviy dorilar qo'shiladi."""
    sxema = (pathlib.Path(__file__).parent.parent / "sxema.sql").read_text()
    with psycopg.connect(DSN, autocommit=True) as c:
        c.execute("DROP TABLE IF EXISTS sotuvlar, dorilar")
        c.execute(sxema)
        c.execute("""INSERT INTO dorilar (nomi, guruh, tannarx, qoldiq) VALUES
            ('Paratsetamol 500 mg', 'og''riq qoldiruvchi', 4500, 50),
            ('Amoksitsillin 500 mg', 'antibiotik', 21000, 10),
            ('Vitamin C 1000 mg', 'vitamin', 16000, 2)""")
    from app.main import app

    return TestClient(app)
