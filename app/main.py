from fastapi import FastAPI

app = FastAPI()


@app.post("/api/parse-job")
async def root():
    return {"message": "Hello World"}