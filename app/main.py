from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from app.routers import ide, submissions
from app.models.database import engine, Base

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Code IDE Platform")

# Mount static files
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Templates
templates = Jinja2Templates(directory="app/templates")

# Include routers
app.include_router(ide.router, prefix="/api", tags=["ide"])
app.include_router(submissions.router, prefix="/api", tags=["submissions"])

@app.get("/")
async def root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/ide/{user_id}")
async def ide_page(request: Request, user_id: str):
    return templates.TemplateResponse("ide.html", {"request": request, "user_id": user_id})
