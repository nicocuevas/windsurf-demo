from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any
import os

app = FastAPI(
    title="Autism Companion API",
    description="API for the Autism Companion POC",
    version="0.1.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Simple health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "healthy"}

# Test endpoint for RAG
@app.get("/api/query")
async def query_rag(query: str):
    # This is a placeholder - will implement RAG logic later
    return {
        "query": query,
        "response": "This is a placeholder response. RAG implementation will be added here.",
        "sources": []
    }

# Test MongoDB connection
@app.get("/api/test-mongo")
async def test_mongo():
    try:
        # Will implement MongoDB connection test
        return {"status": "MongoDB connection successful"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
