from fastapi import FastAPI
import httpx

app = FastAPI(title="My AI Backend")

@app.post("/infer")
async def infer(prompt: str, model: str = "phi"):
    """Send a prompt to Ollama and get a response."""
    async with httpx.AsyncClient(timeout=120) as client:
        response = await client.post(
            "http://localhost:11434/api/generate",
            json={
                "model": model,
                "prompt": prompt,
                "stream": False
            }
        )
    
    data = response.json()
    return {
        "prompt": prompt,
        "response": data.get("response", ""),
        "model": model
    }

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.get("/models")
async def list_models():
    async with httpx.AsyncClient() as client:
        response = await client.get("http://localhost:11434/api/tags")
        return response.json()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)