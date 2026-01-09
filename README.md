# LLM Powered SOAP Notes API

This is a FastAPI-based backend application that converts doctor-patient conversations into structured SOAP (Subjective, Objective, Assessment, Plan) notes using Large Language Models (LLMs) via the Groq API.

## Features

-   **Generate SOAP Notes**: Automatically extracts structured medical notes from raw conversation text.
-   **CRUD Operations**: Create, Read, Update, and Delete SOAP notes.
-   **Doctor Management**: Manage doctor profiles (linked to notes).
-   **FastAPI**: Built on a modern, high-performance web framework.
-   **Database**: Uses SQLAlchemy for database interactions (SQLite by default, easily switchable to PostgreSQL).

## Tech Stack

-   **Framework**: FastAPI
-   **Language**: Python 3.12+
-   **Database ORM**: SQLAlchemy
-   **AI Integration**: Groq API
-   **Validation**: Pydantic

## Prerequisites

-   Python 3.10 or higher
-   [Groq API Key](https://console.groq.com/keys)

## Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/Shobika-k2004/python_backend.git
    cd python_backend
