from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# เปลี่ยน URL ให้ตรงกับ MySQL ของคุณ
# โครงสร้าง: "mysql+pymysql://ชื่อผู้ใช้:รหัสผ่าน@ไอพี:พอร์ต/ชื่อฐานข้อมูล"
# ตัวอย่างด้านล่างใช้ค่าเริ่มต้นของ MySQL (user: root, port: 3306)
SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:Mysql001@localhost:3306/ticketing_db"

# ลบ connect_args={"check_same_thread": False} ออก เพราะใช้แค่กับ SQLite
engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()