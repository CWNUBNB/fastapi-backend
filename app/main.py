from fastapi import FastAPI

from app.controller.festival import router as festival_router

app = FastAPI()

app.include_router(festival_router)


@app.get("/")
async def root():
    return {"message": "Hello, World!"}
