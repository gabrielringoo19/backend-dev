from fastapi import FastAPI
from database import engine, Session, Base
from models import User

app = FastAPI()

users = [
    {"id": 1, "nama": "reno", "kota": "jakarta"},
    {"id": 2, "nama": "budi", "kota": "bandung"},
]

@app.get("/")
def home():
    return {"pesan": "halo, api pertama gue nih"}

@app.get("/users")
def get_users():
    db = Session()
    users = db.query(User).all()
    db.close()
    return [{"id": u.id, "nama": u.nama, "kota": u.kota} for u in users]

@app.get("/users/{user_id}")
def get_users(user_id: int):
    for user in users:
        if user["id"] == user_id:
            return user
    return {"error": "user tidak di temukan"}
    
@app.get("/user/{user_id}/kota")
def get_user_for_kota(user_id: int):
    for user in users:
        if user["id"] == user_id:
            return {"kota": user["kota"]}
    return {"error": "user tidak di temukan"}

@app.post("/users")
def create_user(nama: str, kota: str):
    db = Session()
    user_baru = User(nama=nama, kota=kota)
    db.add(user_baru)
    db.commit()
    db.close()
    return {"pesan": "User berhasil ditambahkan"}

@app.delete("/users")
def delete_user(user_id: int):
    db = Session()
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        db.close()
        return {"error": "User tidak di temukan"}
    db.delete(user)
    db.commit()
    db.close()
    return {"pesan": "User berhasil di hapus"}

#hai