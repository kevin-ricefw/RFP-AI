from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.routes.project_routes import project_router
from app.routes.upload_routes import upload_router
from app.routes.qa_routes import qa_router
from app.routes.web_routes import web_router
from app.routes.rfe_routes import rfe_router

app = FastAPI(title="RFE / RFP Response Copilot")
app.mount("/files/projects", StaticFiles(directory="data/projects"), name="project_files")
app.mount("/files/uploads", StaticFiles(directory="data/uploads"), name="upload_files")

app.include_router(project_router, prefix="/api")
app.include_router(upload_router, prefix="/api")
app.include_router(qa_router, prefix="/api")
app.include_router(rfe_router, prefix="/api")
app.include_router(web_router)


@app.get("/health")
def health_check() -> dict:
    """Return a simple health response for the service."""
    return {"status": "ok", "service": "RFP Response Copilot backend"}
