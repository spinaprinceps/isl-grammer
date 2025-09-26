from fastapi import FastAPI
from app.routes import router as api_router

app = FastAPI(title="ISL Grammar API", version="0.1")

# include routes
app.include_router(api_router)

@app.get("/")
def root():
    return {"message": "ISL Grammar API is running. Use POST /translate"}
