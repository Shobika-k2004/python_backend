from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from ..database import get_db
from ..models import SoapNotes, Doctor
from ..schemas import SOAPCreate, SOAPUpdate, SOAPResponse
from sqlalchemy.future import select
from groq import Groq
import json
import os
from dotenv import load_dotenv
load_dotenv()


router = APIRouter(prefix="/api", tags=["SOAP Notes"])

#Groq client initialization
Groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))



def generate_soap_note(conversation: str) -> dict:
    try:
        print("received conversation : ",conversation)
        print("Generating SOAP note...")
        system_prompt = f"""You are an expert medical assistant. Based on the following conversation between a doctor and a patient, generate a SOAP note in JSON format with the fields: Subjective, Objective, Assessment, and Plan.

            ⚠️ CRITICAL RULES TO FOLLOW FOR SOAP NOTES:
            1. You must properly extarct the contents from the conversation of doctor and patient.
            2. Ensure that the JSON format is strictly followed without any deviations.
            3. Extract SOAP note contents only from the provided conversation.
            4. Do not add any additional explanations or information outside of the JSON format.

            Gaurdrails:
            - If the conversation does not contain enough information to fill a field, use "N/A" as the value for that field.
            - Ensure the output is always in the specified JSON format.
            - Do not include any additional text outside the JSON structure.
            - The json format should not contain any extra spaces or new lines , slashes etc.
            - Also DON'T inlcude '''json''' or ""json"" or ```json``` tags in the output.


            OUTPUT FORMAT:
            {{
                "Subjective": "<subjective_content>",
                "Objective": "<objective_content>",
                "Assessment": "<assessment_content>",
                "Plan": "<plan_content>"
            }}

            Here is the conversation:
            {conversation}

           """
        try:
            response = Groq_client.chat.completions.create(
                model=os.getenv("GROQ_MODEL"),
                messages=[{"role": "user", "content": system_prompt}],
                temperature=0.4
            )

            content = response.choices[0].message.content
            soap_data = json.loads(content)
        
            return soap_data
        except json.JSONDecodeError:
            raise HTTPException(status_code=422,detail="LLM returned invalid JSON")

    except Exception as e:
        raise ValueError(f"Error generating SOAP note: {str(e)}")




# Generate SOAP Note
@router.post("/generate-soap-note", response_model=SOAPResponse,status_code=status.HTTP_201_CREATED)
async def create_soap_note(data: SOAPCreate,db: AsyncSession = Depends(get_db)):
    try:
        # Validate doctor exists
        query = db.execute(select(Doctor).where(Doctor.id == data.doctor_id))
        doctor = query.scalar_one_or_none()

        if not doctor:
            raise HTTPException(status_code=404, detail="Doctor not found")
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred while validating the doctor - {e}")
    
    try:

        soap = generate_soap_note(data.conversation)

        soap_note = SoapNotes(
            doctor_id=data.doctor_id,
            conversation=data.conversation,
            subjective=soap["Subjective"],
            objective=soap["Objective"],
            assessment=soap["Assessment"],
            plan=soap["Plan"]
        )

        db.add(soap_note)
        db.commit()
        db.refresh(soap_note)
        return soap_note

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred while creating the SOAP note - {e}")


# Fetch SOAP Note
@router.get("/fetch-soap-note/{soap_id}",response_model=SOAPResponse)
async def get_soap_note(soap_id: int,db: AsyncSession = Depends(get_db)):
    try:

        result = db.execute(
            select(SoapNotes).where(SoapNotes.id == soap_id)
        )
        soap = result.scalar_one_or_none()

        if not soap:
            raise HTTPException(status_code=404, detail="SOAP note not found")

        return soap
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred while fetching the SOAP note - {e}")


# Update SOAP Note
@router.put("/update-soap-note/{soap_id}",response_model=SOAPResponse)
async def update_soap_note(soap_id: int,update: SOAPUpdate,db: AsyncSession = Depends(get_db)):
    try:
        result = db.execute(
            select(SoapNotes).where(SoapNotes.id == soap_id)
        )
        soap = result.scalar_one_or_none()

        if not soap:
            raise HTTPException(status_code=404, detail="SOAP note not found")

        for field, value in update.dict(exclude_unset=True).items():
            setattr(soap, field, value)

        db.commit()
        db.refresh(soap)
        return soap
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred while updating the SOAP note - {e}")


# Remove SOAP Note
@router.delete("/delete-soap-note/{soap_id}",status_code=status.HTTP_204_NO_CONTENT)
async def delete_soap_note(soap_id: int,db: AsyncSession = Depends(get_db)):
    try:
        result = db.execute(
            select(SoapNotes).where(SoapNotes.id == soap_id)
        )
        soap = result.scalar_one_or_none()

        if not soap:
            raise HTTPException(status_code=404, detail="SOAP note not found")

        db.delete(soap)
        db.commit()
    
    except Exception as e: 
        raise HTTPException(status_code=500, detail=f"An error occurred while deleting the SOAP note - {e}")