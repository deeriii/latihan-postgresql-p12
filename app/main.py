from fastapi import Depends, FastAPI, HTTPException, status
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Matkul

app = FastAPI(title="API KRS dengan PostgreSQL")

# TODO: GET /matkul dan POST /matkul memakai basis data (409 bila kode sudah ada)
class MatkulCreate(BaseModel):
    kode: str = Field(..., max_length=12)
    nama: str
    sks: int = Field(..., ge=1, le=6)
    deskripsi: str | None = None


class MatkulUpdate(BaseModel):
    nama: str
    sks: int = Field(..., ge=1, le=6)
    deskripsi: str | None = None


class MatkulOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    kode: str
    nama: str
    sks: int
    deskripsi: str | None = None


@app.get("/matkul", response_model=list[MatkulOut])
def get_all_matkul(db: Session = Depends(get_db)):
    stmt = select(Matkul).order_by(Matkul.id)
    return db.scalars(stmt).all()


@app.post("/matkul", response_model=MatkulOut, status_code=status.HTTP_201_CREATED)
def create_matkul(payload: MatkulCreate, db: Session = Depends(get_db)):
    existing = db.scalars(select(Matkul).where(Matkul.kode == payload.kode)).first()
    if existing:
        raise HTTPException(status_code=400, detail="Kode mata kuliah sudah terdaftar")

    matkul_baru = Matkul(**payload.model_dump())
    db.add(matkul_baru)
    db.commit()
    db.refresh(matkul_baru)
    return matkul_baru


# --- PENGAYAAN: PUT & DELETE dengan 404 ---
@app.put("/matkul/{kode}", response_model=MatkulOut)
def update_matkul(kode: str, payload: MatkulUpdate, db: Session = Depends(get_db)):
    matkul = db.scalars(select(Matkul).where(Matkul.kode == kode)).first()
    if not matkul:
        raise HTTPException(status_code=404, detail=f"Mata kuliah dengan kode '{kode}' tidak ditemukan")

    matkul.nama = payload.nama
    matkul.sks = payload.sks
    matkul.deskripsi = payload.deskripsi
    db.commit()
    db.refresh(matkul)
    return matkul


@app.delete("/matkul/{kode}", status_code=status.HTTP_204_NO_CONTENT)
def delete_matkul(kode: str, db: Session = Depends(get_db)):
    matkul = db.scalars(select(Matkul).where(Matkul.kode == kode)).first()
    if not matkul:
        raise HTTPException(status_code=404, detail=f"Mata kuliah dengan kode '{kode}' tidak ditemukan")

    db.delete(matkul)
    db.commit()
    return None