# Sentiment Analysis Project

A robust Sentiment Analysis application powered by xAI's Grok model. This project provides both a Command Line Interface (CLI) and a RESTful API (FastAPI) to analyze customer sentiment, emotions, and urgency from text input.

## 🏗 Architecture & Code Flow

The application follows a modular architecture for scalability and maintainability.

### Architectural Diagram
```mermaid
graph TD
    User([User]) -->|Input Text| App[app.py]
    
    subgraph "Entry Points"
        App -->|CLI Mode| CLI[CLI Loop]
        App -->|Server Mode| API[FastAPI Server]
    end
    
    API -->|POST /sentiment| Routes[api/routes.py]
    CLI --> Service[services/sentiment_service.py]
    Routes --> Service
    
    subgraph "Processing Layer"
        Service -->|1. Validate| Validator[utils/validator.py]
        Service -->|2. Get Prompt| Prompt[prompts/sentiment_prompt.py]
        Service -->|3. Request| Grok[services/grok_client.py]
    end
    
    Grok -->|API Call| xAI((xAI Grok API))
    xAI -->|JSON String| Grok
    Grok --> Service
    Service -->|4. Parse & Return| User
```

### Code Flow Documentation
1.  **Input**: User provides text via the CLI or a POST request to `/sentiment`.
2.  **Validation**: `utils/validator.py` ensures the text is not empty and within the character limit (5000 chars).
3.  **Prompt Engineering**: `prompts/sentiment_prompt.py` defines the system instruction, forcing the model to return a structured JSON response with specific fields (sentiment, confidence, emotion, urgency, explanation, recommendation).
4.  **API Interaction**: `services/grok_client.py` uses the `openai` library to communicate with xAI's v1 endpoint using the API key and model configured in `config.py`.
5.  **Parsing**: `services/sentiment_service.py` extracts the JSON from the model's response (using Regex for robustness) and returns a Python dictionary.
6.  **Response**: The result is printed to the console (CLI) or returned as a JSON response (API).

## 📁 File Structure & Modules

-   **`app.py`**: The main entry point. Supports CLI mode (default) and Server mode (`--server`).
-   **`config.py`**: Handles configuration and environment variables.
-   **`requirements.txt`**: Lists all Python dependencies (FastAPI, OpenAI, Pydantic, etc.).
-   **`prompts/sentiment_prompt.py`**: Contains the `SYSTEM_PROMPT` for the Grok model.
-   **`services/grok_client.py`**: Low-level client for xAI API interaction.
-   **`services/sentiment_service.py`**: Orchestrates validation, prompt application, and response parsing.
-   **`models/response_model.py`**: Defines the `SentimentResponse` Pydantic model for data integrity.
-   **`api/routes.py`**: Defines the FastAPI application and endpoints.
-   **`utils/validator.py`**: Contains input validation logic.
-   **`utils/logger.py`**: (Placeholder) For system-wide logging.

## 🚀 Getting Started

### 1. Installation
Install the required dependencies:
```bash
pip install -r requirements.txt
```

### 2. Configuration
Create a `.env` file in the root directory and add your xAI API key:
```env
GROK_API_KEY=your_actual_api_key_here
```
Alternatively, you can edit `config.py` directly (not recommended for production).

### 3. Usage

#### **Option A: CLI Mode (Interactive)**
Run the application directly to start the interactive CLI:
```bash
python app.py
```

#### **Option B: Server Mode (FastAPI)**
Start the REST API server:
```bash
python app.py --server
```
The API will be available at `http://localhost:8000`. You can access the interactive documentation at `http://localhost:8000/docs`.

**Example API Request:**
```bash
curl -X POST "http://localhost:8000/sentiment" \
     -H "Content-Type: application/json" \
     -d '{"text": "I am very happy with the service!"}'
```

## 🧪 Testing
Run the automated test suite:
```bash
python -m pytest tests/test_sentiment.py
```
