# AI Backend

A local-first AI inference API built with FastAPI and Ollama. It accepts a prompt over HTTP, forwards it to a locally running language model, and returns the generated response. No external AI API keys are required.

## Features

- REST endpoint for text generation (`POST /infer`)
- Health check endpoint (`GET /health`)
- Model listing endpoint (`GET /models`)
- Fully asynchronous request handling with `httpx` and FastAPI
- Interactive API documentation generated automatically (Swagger UI)

## Architecture

```
Client (browser, curl, or app)
        │
        ▼
FastAPI server  (port 8000)
        │
        ▼
Ollama server   (port 11434)
        │
        ▼
Local model     (e.g. phi, mistral, llama2)
```

## Prerequisites

- Python 3.9 or newer
- [Ollama](https://ollama.com) installed and running
- At least 8 GB of RAM (16 GB recommended for larger models)

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/YOUR-USERNAME/my-ai-backend.git
   cd my-ai-backend
   ```

2. Create and activate a virtual environment:

   ```bash
   python3 -m venv venv
   source venv/bin/activate        # macOS / Linux
   venv\Scripts\activate           # Windows
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Download a model:

   ```bash
   ollama pull phi
   ```

## Running the Application

Start the two services in separate terminals.

**Terminal 1: Ollama**

```bash
ollama serve
```

**Terminal 2: FastAPI**

```bash
python main.py
```

The API is now available at `http://localhost:8000`. Interactive documentation is at `http://localhost:8000/docs`.

## API Reference

### `POST /infer`

Sends a prompt to the model and returns the response.

| Parameter | Type   | Required | Default | Description                  |
|-----------|--------|----------|---------|------------------------------|
| `prompt`  | string | Yes      | None    | The text to send to the model |
| `model`   | string | No       | `phi`   | The Ollama model to use       |

Example request:

```bash
curl -X POST "http://localhost:8000/infer?prompt=What%20is%20AI%3F&model=phi"
```

Example response:

```json
{
  "prompt": "What is AI?",
  "response": "AI is the field of computer science focused on...",
  "model": "phi"
}
```

### `GET /health`

Returns the service status.

```json
{ "status": "healthy" }
```

### `GET /models`

Returns the models installed in Ollama, as reported by Ollama's `/api/tags` endpoint.

## Project Structure

```
my-ai-backend/
├── main.py            # FastAPI application and routes
├── requirements.txt   # Python dependencies
├── .gitignore         # Files excluded from version control
└── README.md
```

## Configuration

The Ollama address is currently set in `main.py` as `http://localhost:11434`. To point the backend at a different Ollama host, change that URL in the source.

## Troubleshooting

| Symptom | Cause | Resolution |
|---------|-------|------------|
| `ModuleNotFoundError: No module named 'fastapi'` | Dependencies not installed in the active environment | Activate the virtual environment and run `pip install -r requirements.txt` |
| `Connection refused` on port 11434 | Ollama is not running | Run `ollama serve` in a separate terminal |
| `Connection refused` on port 8000 | FastAPI is not running | Run `python main.py` |
| `model not found` | The model has not been downloaded | Run `ollama pull <model-name>` |
| Requests time out | The model is loading or the hardware is limited | Wait for the first response, or use a smaller model |

## Roadmap

- Response caching with Redis
- Streaming responses
- Background job processing with Celery or Arq
- Containerization with Docker

## License

This project is licensed under the MIT License.
