import asyncio
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from app.database import SessionLocal
from app.models import Doctor

async def seed():
    session = SessionLocal()
    try:
        doctor = Doctor(name="Dr. Kumar", specialization="General Medicine")
        session.add(doctor)
        session.commit()
        print(f"Created doctor_id: {doctor.id}, doctor: {doctor.name}")

    finally:
        session.close()

if __name__ == "__main__":
    asyncio.run(seed())
