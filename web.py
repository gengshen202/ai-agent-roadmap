from fastapi import FastAPI,Request,HTTPException
from fastapi.templating import Jinja2Templates
import csv
from fastapi.staticfiles import StaticFiles
import config

app=FastAPI()
app.mount("/static",StaticFiles(directory="static"),name="static")
templates=Jinja2Templates(directory="templates")



@app.get("/movie/{rank}")
def detail(request:Request,rank:str):
    with open("top250_with_summary.csv",encoding="utf-8-sig")as f:
        movies=list(csv.DictReader(f))

    movie=None
    for m in movies:
        if m['排名']==rank:
            movie=m
            break

    if movie is None:
        raise HTTPException(status_code=404,detail="没有这部电影")

    return templates.TemplateResponse(
        request=request,name="detail.html",context={"movie":movie}
    )

@app.get("/")
def home(request:Request,q : str=""):
    with open("top250_with_summary.csv",encoding="utf-8-sig")as f:
        movies=list(csv.DictReader(f))

    if q:
        movies=[m for m in movies if q in m['片名']]

    return templates.TemplateResponse(
        request=request,name="index.html",
        context={"movies":movies,"site_title": config.SITE_TITLE}
    )
