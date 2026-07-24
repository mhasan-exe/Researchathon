from fastapi import FastAPI

app = FastAPI()
@app.get("/")
def dat():
    return{"id": 1, "name": "John Doe", "email": "john.doe@example.com"}