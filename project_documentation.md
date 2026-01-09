# LLM Powered SOAP Notes API - Project Documentation

## 1. Problem Understanding & Assumptions
**Problem:** Reviewing and summarizing doctor-patient conversations into structured SOAP (Subjective, Objective, Assessment, Plan) notes is time-consuming for medical professionals. This API automates this process using Large Language Models (LLMs).

**Assumptions:**
- The input conversation is a text transcript of a dialogue between a doctor and a patient.
- The system uses an external LLM provider (Groq) for processing.
- The system is designed for a single-tenant or internal tool usage context (based on simple auth/user structure).
- Data privacy/HIPAA compliance would be a future enhancement (currently standard HTTP/Database storage).

## 2. High-Level Design & Architecture
The application is built using a micro-framework architecture with **FastAPI** (Python).

*   **API Layer**: FastAPI handles HTTP requests, input validation (Pydantic), and routing.
*   **Service Layer**: `routers/soap_note.py` contains the core logic for interacting with the LLM and database.
*   **Data Layer**: SQLAlchemy ORM manages interactions with the Relational Database (likely SQLite/PostgreSQL).
*   **AI Access Layer**: Integration with Groq API to generate SOAP notes.

## 3. Database Schema
The database consists of two primary relational entities:

### `doctors` Table
*   `id` (Integer, PK): Unique identifier.
*   `name` (String): Doctor's name.
*   `specialization` (String): Medical specialization.
*   `created_at`: Timestamp.

### `soap_notes` Table
*   `id` (Integer, PK): Unique identifier.
*   `doctor_id` (Integer, FK): Link to the `doctors` table.
*   `conversation` (Text): The raw input transcript.
*   `subjective` (Text): Patient's stated symptoms/feelings.
*   `objective` (Text): Doctor's observations/measurements.
*   `assessment` (Text): Diagnosis.
*   `plan` (Text): Treatment plan.
*   `created_at`, `updated_at`: Timestamps.

## 4. External API Integration
The system integrates with **Groq API**.
*   **Model**: Configurable via `GROQ_MODEL` environment variable.
*   **Prompt Engineering**: A structured system prompt is used to enforce JSON output format adhering to SOAP structure.
*   **Validation**: The output from the LLM is parsed as JSON. If the LLM fails to produce valid JSON, the system raises a 422 error.

## 5. Data Flow
1.  **Request**: Client sends `POST /api/generate-soap-note` with `doctor_id` and `conversation` text.
2.  **Validation**: Pydantic validates input types; Application checks if `doctor_id` exists in DB.
3.  **Processing**:
    *   System constructs a prompt with the conversation.
    *   Sends request to Groq API.
    *   Receives and parses JSON response.
4.  **Persistence**: The structured SOAP note is saved to the `soap_notes` database table linked to the doctor.
5.  **Response**: The saved SOAP note object is returned to the client.

## 6. Error Handling & Resilience Strategy
*   **Input Validation**: Fast rejection of invalid data types or missing fields using Pydantic.
*   **Entity Validation**: Checks for existence of related entities (e.g., Doctor) before processing.
*   **LLM Failures**:
    *   `json.JSONDecodeError`: Handles cases where the LLM constructs malformed JSON.
    *   `Exception` catch-all: Wraps unexpected errors during generation or DB commit, returning HTTP 500.
*   **HTTP Status Codes**: Uses semantic codes (201 Created, 404 Not Found, 422 Unprocessable Entity, 500 Internal Server Error).

## 7. Testing Strategy
*   **Unit Tests**:
    *   Test Pydantic schemas (valid/invalid inputs).
    *   Mock Groq API responses to valid logic without incurring costs/latency.
*   **Integration Tests**:
    *   Use a test database (sqlite in-memory) to verify full request flow: DB insert -> LLM Mock -> DB Select.

## 8. Trade-offs, Limitations, & Improvements
*   **Trade-offs**:
    *   *Synchronous Processing*: The current implementation processes the LLM request synchronously. Large conversations might time out. **Improvement**: Check `BackgroundTasks` or Celery for async processing.
    *   *Prompt Fragility*: relying on LLM to output perfect JSON can be flaky. **Improvement**: Use libraries like `instructor` or stricter structured output modes if available.
*   **Limitations**:
    *   No authentication/authorization on endpoints.
    *   No rate limiting.
*   **Future Improvements**:
    *   Add User Authentication (OAuth2).
    *   Implement retries for LLM API calls.
    *   Add HTTPS and encrypt sensitive patient data (HIPAA compliance).
