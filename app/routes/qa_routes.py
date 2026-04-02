from fastapi import APIRouter, HTTPException
from app.schemas import AskRequest, AskResponse, CitationItem
from app.services.project_service import get_project_by_id
from app.services.qa_service import create_mock_response
from app.services.rfe_service import add_communication

qa_router = APIRouter()


@qa_router.post("/ask", response_model=AskResponse)
def ask_question(request: AskRequest) -> AskResponse:
    """Return a general chatbot response or a project-specific answer if project_id is provided."""
    project_id = request.project_id.strip() if request.project_id else None
    if project_id:
        project = get_project_by_id(project_id)
        if not project:
            raise HTTPException(status_code=404, detail="Project not found")

    result = create_mock_response(project_id, request.question)
    stored_rfe_id = request.rfe_id.strip() if request.rfe_id else None
    try:
        add_communication(stored_rfe_id, result["question"], result["draft_response"], project_id=project_id)
    except ValueError:
        add_communication(None, result["question"], result["draft_response"], project_id=project_id)

    citations = [CitationItem(**citation) for citation in result["citations"]]

    return AskResponse(
        question=result["question"],
        project_id=result["project_id"],
        draft_response=result["draft_response"],
        support_status=result["support_status"],
        citations=citations,
        gaps=result["gaps"],
        confidence=result["confidence"],
    )
