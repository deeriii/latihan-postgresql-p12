from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database import engine
from app.models import Matkul

with Session(engine) as db:
    matkul_baru = Matkul(kode="IF25-22030", nama="Kecerdasan Buatan", sks=3)
    db.add(matkul_baru)
    db.commit()
    print("Berhasil menambahkan:", matkul_baru.kode, "-", matkul_baru.nama)