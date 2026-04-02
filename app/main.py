from fastapi import FastAPI
from .database import engine, Base
from . import models

# สั่งให้ SQLAlchemy สร้างตารางทั้งหมดใน Database (ถ้าตารางไหนมีอยู่แล้วมันจะข้ามไป)
# models.Base.metadata.create_all(bind=engine)

# สร้างแอปพลิเคชัน FastAPI
app = FastAPI(title="Event Ticketing API")

# สร้าง API Endpoint หน้าแรกเพื่อทดสอบว่าเซิร์ฟเวอร์รันติดไหม
@app.get("/")
def read_root():
    return {"message": "Welcome to Event Ticketing API! ระบบ Backend เริ่มทำงานแล้วครับ"}