from sqlalchemy import Column, Integer, Text, DateTime, String, ForeignKey
from sqlalchemy.sql import func 
from sqlalchemy.orm import relationship
from .database import Base



class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    specialization = Column(String(100), nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    soap_notes = relationship("SoapNotes",back_populates="doctor",cascade="all, delete")



class SoapNotes(Base):
    __tablename__ = "soap_notes"

    id = Column(Integer, primary_key=True, index=True)
    doctor_id = Column(Integer, ForeignKey("doctors.id"), nullable=False)
    conversation = Column(Text, nullable=False)
    subjective = Column(Text, nullable=False)
    objective = Column(Text, nullable=False)
    assessment = Column(Text, nullable=False)
    plan = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    doctor = relationship("Doctor", back_populates="soap_notes")

