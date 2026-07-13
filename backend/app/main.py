from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import auth, profiles
from app.db import session

app = FastAPI(title="TeluguMatrimony API")

app.include_router(auth.router)
app.include_router(profiles.router)

# Allow CORS for local frontend during development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup_event():
    # import models and create tables in dev
    from app import models
    models.Base.metadata.create_all(bind=session.engine)


@app.get("/health")
def health_check():
    return {"status": "ok"}
