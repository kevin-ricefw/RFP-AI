from typing import List
from fastapi import APIRouter, HTTPException
from app.schemas import ProjectCreateRequest, ProjectResponse
from app.services.project_service import create_project, get_all_projects, get_project_by_id, delete_project
from app.services.file_service import get_project_documents

project_router = APIRouter()


@project_router.get("/projects", response_model=List[ProjectResponse])
def list_projects() -> List[ProjectResponse]:
    """Return the list of saved projects."""
    return get_all_projects()


@project_router.post("/projects/create", response_model=ProjectResponse)
def create_project_route(request: ProjectCreateRequest) -> ProjectResponse:
    """Create a new project and folder structure."""
    project = create_project(request.project_name)
    return project


@project_router.delete("/projects/{project_id}")
def delete_project_route(project_id: str) -> dict:
    """Delete a project and its associated documents."""
    success = delete_project(project_id)
    if not success:
        raise HTTPException(status_code=404, detail="Project not found")
    return {"message": f"Project '{project_id}' deleted"}


@project_router.get("/projects/{project_id}/documents")
def get_project_documents_route(project_id: str) -> List[dict]:
    """Return uploaded documents for a selected project."""
    project = get_project_by_id(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return get_project_documents(project_id)
