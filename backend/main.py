from fastapi import FastAPI 
from core.config import Settings

# previous code (first code to create api request)
# app=FastAPI(title="Blog",version="0.1.0")

# @app.get("/")
# def hello():
#     return {"msg":"Hello FastAPI"}

# now changing variables from another python file i.e config by importing its class 

app=FastAPI(title=Settings.Project_Title,version=Settings.Project_Version)
@app.get("/")
def hello():
    return {"msg":"Hello FastAPI"}
    