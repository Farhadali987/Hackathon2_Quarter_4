from fastapi import FastAPI

# Create a simple FastAPI app without any complex dependencies
app = FastAPI(title="Test Server", version="1.0.0")

@app.get("/")
async def root():
    return {"message": "Server is running!"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "test-backend-api"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000, log_level="info")