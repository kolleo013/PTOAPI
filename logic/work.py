from fastapi import FastAPI
from bd import get_data

app = FastAPI()

@app.get("/set_of_documens")
def read_data():
    return get_data()
    print(read_data)