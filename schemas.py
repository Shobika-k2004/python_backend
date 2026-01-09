from pydantic import BaseModel , Field
from datetime import datetime
from typing import Optional 


class DoctorCreate(BaseModel):
    name: str 
    specialization: Optional[str]


class DoctorResponse(BaseModel):
    id: int
    name: str
    specialization: Optional[str]

    class Config:
        from_attributes = True


class SOAPCreate(BaseModel):
    doctor_id: int
    conversation: str = Field(..., min_length=20)


class SOAPUpdate(BaseModel):
    conversation: Optional[str] = None
    subjective: Optional[str] = None
    objective: Optional[str] = None
    assessment: Optional[str] = None
    plan: Optional[str] = None


class SOAPResponse(BaseModel):
    id: int
    doctor: DoctorResponse
    conversation: str
    subjective: str
    objective: str
    assessment: str
    plan: str
    created_at: datetime

    class Config:
        from_attributes = True