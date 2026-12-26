from fastapi import FastAPI

app = FastAPI(title="Enterprise RAG KM API", version="0.1.0")


@app.get("/health")
def health_check():
    return {"status": "ok", "message": "RAG API server is running"}

@app.get("/")
def root():
    return {"service": "enterprise-rag-api", "docs": "/docs"}