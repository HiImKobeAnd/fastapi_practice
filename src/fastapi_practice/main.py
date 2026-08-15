from fastapi import FastAPI, Request, Response, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from typing import Annotated

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

wifiEnabled = True
motions = ["Hug", "Wave", "Dance"]


@app.get("/")
async def index(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"wifi_status": wifiEnabled, "motions": motions},
    )


@app.get("/status")
def status():
    return {"Alive"}


@app.get("/wifi", response_class=HTMLResponse)
def getUsers():
    global wifiEnabled
    return f"""
    Wifi Enabled: {wifiEnabled}
    """


@app.post("/wifi")
def toggleWifi():
    global wifiEnabled
    wifiEnabled = not wifiEnabled
    return Response()


@app.get("/motion/list")
def getMotionsList(request: Request):
    global motions
    return templates.TemplateResponse(
        request=request, name="motion_list.html", context={"motions": motions}
    )


@app.post("/motion")
def addMotion(request: Request, motion: Annotated[str, Form()]):
    global motions
    motions.append(motion)
    return templates.TemplateResponse(
        request=request, name="motion_list.html", context={"motions": motions}
    )
