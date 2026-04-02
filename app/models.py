from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)

    # ความสัมพันธ์: 1 User สามารถมีการจอง (bookings) ได้หลายครั้ง
    bookings = relationship("Booking", back_populates="user")

class Event(Base):
    __tablename__ = "events"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    total_tickets = Column(Integer, nullable=False)
    available_tickets = Column(Integer, nullable=False)
    event_date = Column(DateTime, nullable=False)

    # ความสัมพันธ์: 1 งานคอนเสิร์ต สามารถมีการจอง (bookings) ได้หลายใบ
    bookings = relationship("Booking", back_populates="event")

class Booking(Base):
    __tablename__ = "bookings"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    event_id = Column(Integer, ForeignKey("events.id"), nullable=False)
    status = Column(String(20), default="pending") # สถานะเริ่มต้นคือรอจ่ายเงิน
    created_at = Column(DateTime, default=datetime.utcnow)

    # เชื่อมกลับไปหาตาราง User และ Event ให้ดึงข้อมูลมาดูง่ายๆ
    user = relationship("User", back_populates="bookings")
    event = relationship("Event", back_populates="bookings")