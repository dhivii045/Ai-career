from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api import auth, chat
from .db import session, models

models.Base.metadata.create_all(bind=session.engine)

app = FastAPI(title="AI Education Adviser API")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5174"], # Updated port
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api/v1/auth", tags=["auth"])
app.include_router(chat.router, prefix="/api/v1/chat", tags=["chat"])
# app.include_router(profile.router, prefix="/api/v1/profile", tags=["profile"])

@app.get("/")
async def root():
    return {"message": "Welcome to AI Education Adviser API"}

