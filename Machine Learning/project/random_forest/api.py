import pickle
import pandas as pd
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field

app = FastAPI(title="Student placment Predictions API")

model = pickle.load(open("random_forest_model.pkl","rb"))

templates = Jinja2Templates(directory="templates")

class students(BaseModel):
    IQ : int = Field(...,ge=50,le=200,example=110)
    CGPA : float = Field(...,ge=0,le=10,example=8.2)
    tenth_marks : float = Field(...,ge=0,le=100,example=85)
    communication_skills : int = Field(...,ge=1,le=10,example=8)

'''@app.get("/")
def home():
    return {"message":"Placement prediction api is running. Visit /docs to try it"}

'''

@app.get("/",response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request = request,
        name = "index.html"
    )



@app.post()