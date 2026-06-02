from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.routes import chat_routes, system_routes

app = FastAPI(title="Project Neuro-Surrogate (FRIDAY)")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(chat_routes.router, prefix="/api/chat", tags=["Chat"])
app.include_router(system_routes.router, prefix="/api/system", tags=["System"])

@app.get("/")
def read_root():
    return {"message": "Welcome to Project Neuro-Surrogate (FRIDAY) API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.app:app", host="0.0.0.0", port=8000, reload=True)
