# main.py
from fastapi import FastAPI
from routes import router  # Cambia de ".routes" a "routes"
import uvicorn

app = FastAPI()
app.include_router(router)

@app.get("/")
async def root():
    return {"message": "API funcionando"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="198.0.0.5", port=8000, reload=True)