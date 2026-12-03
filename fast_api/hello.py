from fastapi import FastAPI  

app = FastAPI()

"""@app.get("/")
def read_root():
    return {"Hello": "World"}"""


@app.post("/greet")
def greet_user(name: str):
    return {"message":  f"Hello, {name}!"}