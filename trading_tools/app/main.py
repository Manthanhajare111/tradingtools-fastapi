from fastapi import FastAPI
from app.api.v1 import users
from app.core.config import settings

app = FastAPI(title=settings.APP_NAME, debug=settings.DEBUG)

# Register routers
app.include_router(users.router, prefix="/api/v1/users", tags=["Users"])

@app.get("/")
def home():
    return {"message": "Welcome to FastAPI Template!"}
