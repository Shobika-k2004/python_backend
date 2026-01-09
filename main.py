from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers.soap_note import router as soap_notes
from .database import Base, engine


# Create all tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="LLM Powered SOAP Notes API",
    description="Converts doctor-patient conversations into structured SOAP notes using an GPT OSS LLM",
    version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



@app.get("/")
async def root():
    return {"message": "Welcome to the LLM Powered SOAP Notes API"}


#soap notes router
app.include_router(soap_notes)