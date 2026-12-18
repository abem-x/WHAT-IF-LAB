
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Create the AE application
app = FastAPI(
    title="AE AI Assistant",
    description="The AI learning assistant for WHAT IF LAB",
    version="1.0.0"
)

# Allow the WHAT IF LAB website to communicate with AE
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # We will restrict this before deployment
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Welcome endpoint
@app.get("/")
async def home():
    return {
        "status": "online",
        "assistant": "AE",
        "message": "Welcome to WHAT IF LAB. AE is ready!"
    }

# Health check endpoint
@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "assistant": "AE"
    }
