from fastapi import APIRouter, Request, Form, UploadFile, File
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from app.services.project_service import get_all_projects, create_project, get_project_by_id, delete_project
from app.services.file_service import save_project_document, parse_and_store_rfp, get_project_documents, delete_project_document
from app.services.qa_service import create_mock_response
from app.services.rfe_service import (
    add_communication,
    add_rfe_document,
    create_rfe,
    delete_rfe,
    delete_rfe_document,
    get_all_rfes,
    get_communication_history,
    get_rfe_by_id,
    get_rfe_documents,
)

web_router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


def build_context(request: Request, **kwargs) -> dict:
    """Build the template context used by the web pages."""
    context = {
        "request": request,
        "projects": get_all_projects(),
        "rfes": get_all_rfes(),
    }
    context.update(kwargs)
    return context


@web_router.get("/", response_class=RedirectResponse)
def home(request: Request) -> RedirectResponse:
    """Redirect the root URL to the project management page."""
    return RedirectResponse(url="/projects")


@web_router.get("/projects", response_class=HTMLResponse)
def projects_page(request: Request, project_id: str | None = None) -> HTMLResponse:
    """Render the project management page and optionally show project documents."""
    project_docs = []
    if project_id:
        project_docs = get_project_documents(project_id)

    return templates.TemplateResponse(
        "projects.html",
        build_context(request, selected_project=project_id or "", project_docs=project_docs),
    )


@web_router.get("/response", response_class=HTMLResponse)
def response_page(request: Request, rfe_id: str | None = None) -> HTMLResponse:
    """Render the RFE response page."""
    selected_rfe = rfe_id or ""
    rfe_docs = []
    communication_history = []
    selected_rfe_data = None
    if selected_rfe:
        selected_rfe_data = get_rfe_by_id(selected_rfe)
        rfe_docs = get_rfe_documents(selected_rfe)
        communication_history = get_communication_history(selected_rfe)

    return templates.TemplateResponse(
        "response.html",
        build_context(
            request,
            selected_rfe=selected_rfe,
            selected_rfe_data=selected_rfe_data,
            rfe_docs=rfe_docs,
            communication_history=communication_history,
        ),
    )


@web_router.post("/web/create-project", response_class=HTMLResponse)
def web_create_project(request: Request, project_name: str = Form(...)) -> HTMLResponse:
    """Create a new project from the web form."""
    if not project_name.strip():
        return templates.TemplateResponse(
            "projects.html",
            build_context(request, error_message="Enter a project name."),
        )

    project = create_project(project_name.strip())
    return templates.TemplateResponse(
        "projects.html",
        build_context(
            request,
            success_message=f"Project '{project.project_name}' created.",
            selected_project=project.project_id,
            project_docs=[],
        ),
    )


@web_router.post("/web/remove-project", response_class=HTMLResponse)
def web_remove_project(request: Request, project_id: str = Form(...)) -> HTMLResponse:
    """Remove a project and its associated documents."""
    if not project_id.strip():
        return templates.TemplateResponse(
            "projects.html",
            build_context(request, error_message="Choose a project to remove."),
        )

    success = delete_project(project_id.strip())
    if not success:
        return templates.TemplateResponse(
            "projects.html",
            build_context(request, error_message="Project not found."),
        )

    return templates.TemplateResponse(
        "projects.html",
        build_context(request, success_message=f"Project '{project_id}' removed.", project_docs=[]),
    )


@web_router.post("/web/remove-project-document", response_class=HTMLResponse)
def web_remove_project_document(
    request: Request,
    document_id: int = Form(...),
    project_id: str = Form(...),
) -> HTMLResponse:
    """Remove a specific document from an existing project."""
    if not project_id.strip():
        return templates.TemplateResponse(
            "projects.html",
            build_context(request, error_message="Project context is required."),
        )

    success = delete_project_document(document_id)
    if not success:
        return templates.TemplateResponse(
            "projects.html",
            build_context(request, error_message="Document not found.", selected_project=project_id),
        )

    return templates.TemplateResponse(
        "projects.html",
        build_context(
            request,
            success_message="Document removed.",
            selected_project=project_id,
            project_docs=get_project_documents(project_id),
        ),
    )


@web_router.post("/web/create-rfe", response_class=HTMLResponse)
def web_create_rfe(
    request: Request,
    client_name: str = Form(...),
    rfe_name: str = Form(...),
    rfe_date: str = Form(...),
) -> HTMLResponse:
    if not client_name.strip() or not rfe_name.strip() or not rfe_date.strip():
        return templates.TemplateResponse(
            "response.html",
            build_context(request, error_message="Client name, RFE name, and date are required."),
        )

    try:
        rfe = create_rfe(client_name.strip(), rfe_name.strip(), rfe_date.strip())
    except ValueError as err:
        return templates.TemplateResponse(
            "response.html",
            build_context(request, error_message=str(err)),
        )

    return templates.TemplateResponse(
        "response.html",
        build_context(
            request,
            success_message=f"Created RFE '{rfe['rfe_name']}'.",
            selected_rfe=rfe["rfe_id"],
            selected_rfe_data=rfe,
            rfe_docs=[],
            communication_history=[],
        ),
    )


@web_router.post("/web/delete-rfe", response_class=HTMLResponse)
def web_delete_rfe(request: Request, rfe_id: str = Form(...)) -> HTMLResponse:
    if not rfe_id.strip():
        return templates.TemplateResponse(
            "response.html",
            build_context(request, error_message="Choose an RFE to delete."),
        )

    success = delete_rfe(rfe_id.strip())
    if not success:
        return templates.TemplateResponse(
            "response.html",
            build_context(request, error_message="RFE not found."),
        )

    return templates.TemplateResponse(
        "response.html",
        build_context(request, success_message=f"Deleted RFE '{rfe_id.strip()}'."),
    )


@web_router.post("/web/upload-rfe-doc", response_class=HTMLResponse)
def web_upload_rfe_doc(
    request: Request,
    rfe_id: str = Form(...),
    file: UploadFile = File(...),
) -> HTMLResponse:
    rfe_id = rfe_id.strip()
    if not rfe_id:
        return templates.TemplateResponse(
            "response.html",
            build_context(request, error_message="Choose an RFE to upload a document."),
        )

    try:
        add_rfe_document(rfe_id, file)
    except ValueError as err:
        return templates.TemplateResponse(
            "response.html",
            build_context(request, error_message=str(err)),
        )

    return templates.TemplateResponse(
        "response.html",
        build_context(
            request,
            success_message=f"Uploaded document for RFE '{rfe_id}'.",
            selected_rfe=rfe_id,
            selected_rfe_data=get_rfe_by_id(rfe_id),
            rfe_docs=get_rfe_documents(rfe_id),
            communication_history=get_communication_history(rfe_id),
        ),
    )


@web_router.post("/web/remove-rfe-document", response_class=HTMLResponse)
def web_remove_rfe_document(
    request: Request,
    document_id: int = Form(...),
    rfe_id: str = Form(...),
) -> HTMLResponse:
    rfe_id = rfe_id.strip()
    if not rfe_id:
        return templates.TemplateResponse(
            "response.html",
            build_context(request, error_message="RFE ID is required."),
        )

    success = delete_rfe_document(document_id)
    if not success:
        return templates.TemplateResponse(
            "response.html",
            build_context(request, error_message="Document not found.", selected_rfe=rfe_id),
        )

    return templates.TemplateResponse(
        "response.html",
        build_context(
            request,
            success_message="RFE document removed.",
            selected_rfe=rfe_id,
            selected_rfe_data=get_rfe_by_id(rfe_id),
            rfe_docs=get_rfe_documents(rfe_id),
            communication_history=get_communication_history(rfe_id),
        ),
    )


@web_router.post("/web/add-communication", response_class=HTMLResponse)
def web_add_communication(
    request: Request,
    rfe_id: str = Form(...),
    question: str = Form(...),
    answer: str = Form(...),
) -> HTMLResponse:
    rfe_id = rfe_id.strip()
    if not rfe_id or not question.strip() or not answer.strip():
        return templates.TemplateResponse(
            "response.html",
            build_context(request, error_message="RFE, question, and answer are required."),
        )

    try:
        add_communication(rfe_id, question.strip(), answer.strip())
    except ValueError as err:
        return templates.TemplateResponse(
            "response.html",
            build_context(request, error_message=str(err)),
        )

    return templates.TemplateResponse(
        "response.html",
        build_context(
            request,
            success_message="Added communication history entry.",
            selected_rfe=rfe_id,
            selected_rfe_data=get_rfe_by_id(rfe_id),
            rfe_docs=get_rfe_documents(rfe_id),
            communication_history=get_communication_history(rfe_id),
        ),
    )


@web_router.post("/web/upload-document", response_class=HTMLResponse)
def web_upload_document(
    request: Request,
    project_id: str = Form(""),
    new_project_name: str = Form(""),
    category: str = Form(...),
    file: UploadFile = File(...),
) -> HTMLResponse:
    """Upload a project document from the web form."""
    project_id = project_id.strip()
    new_project_name = new_project_name.strip()

    if new_project_name:
        project = create_project(new_project_name)
        project_id = project.project_id
    elif project_id:
        project = get_project_by_id(project_id)
    else:
        return templates.TemplateResponse(
            "projects.html",
            build_context(request, error_message="Choose an existing project or enter a new project name."),
        )

    if not project:
        return templates.TemplateResponse(
            "projects.html",
            build_context(request, error_message="Project not found."),
        )

    try:
        save_project_document(project_id, category, file)
    except ValueError as err:
        return templates.TemplateResponse(
            "projects.html",
            build_context(request, error_message=str(err)),
        )

    message = f"Uploaded {file.filename} to {category} for project {project.project_name}."
    if new_project_name:
        message = f"Created project {project.project_name} and uploaded {file.filename} to {category}."

    return templates.TemplateResponse(
        "projects.html",
        build_context(
            request,
            success_message=message,
            selected_project=project_id,
            project_docs=get_project_documents(project_id),
        ),
    )


@web_router.post("/web/upload-rfp", response_class=HTMLResponse)
def web_upload_rfp(request: Request, file: UploadFile = File(...)) -> HTMLResponse:
    """Upload an RFP/RFE file from the web form and display extracted sections."""
    if not file.filename:
        return templates.TemplateResponse(
            "response.html",
            build_context(request, error_message="Choose an RFP/RFE file."),
        )

    try:
        document_id, filename, sections = parse_and_store_rfp(file)
    except ValueError:
        return templates.TemplateResponse(
            "response.html",
            build_context(request, error_message="Only PDF and DOCX files are supported."),
        )
    except Exception as exc:
        return templates.TemplateResponse(
            "response.html",
            build_context(request, error_message=f"Upload failed: {exc}"),
        )

    return templates.TemplateResponse(
        "response.html",
        build_context(
            request,
            success_message=f"Uploaded {filename} and extracted sections.",
            rfp_sections=sections,
        ),
    )


@web_router.post("/web/ask", response_class=HTMLResponse)
def web_ask_question(
    request: Request,
    project_id: str = Form(...),
    question: str = Form(...),
    rfe_id: str = Form(""),
) -> HTMLResponse:
    """Ask a mock question about a project and display the result."""
    if not project_id:
        return templates.TemplateResponse(
            "response.html",
            build_context(request, error_message="Choose a project for the question."),
        )
    if not rfe_id.strip():
        return templates.TemplateResponse(
            "response.html",
            build_context(request, error_message="Select an RFE before asking a question."),
        )
    if not question.strip():
        return templates.TemplateResponse(
            "response.html",
            build_context(request, error_message="Type a question first."),
        )

    project = get_project_by_id(project_id)
    if not project:
        return templates.TemplateResponse(
            "response.html",
            build_context(request, error_message="Project not found."),
        )

    rfe = get_rfe_by_id(rfe_id.strip())
    if not rfe:
        return templates.TemplateResponse(
            "response.html",
            build_context(request, error_message="Selected RFE not found."),
        )

    answer = create_mock_response(project_id, question.strip())
    stored_rfe_id = rfe_id.strip() if rfe_id.strip() else None
    try:
        add_communication(stored_rfe_id, question.strip(), answer["draft_response"], project_id=project_id)
    except ValueError:
        add_communication(None, question.strip(), answer["draft_response"], project_id=project_id)
        stored_rfe_id = None

    context_kwargs = {
        "success_message": "Mock answer generated.",
        "ask_result": answer,
    }

    if stored_rfe_id:
        context_kwargs.update(
            {
                "selected_rfe": stored_rfe_id,
                "selected_rfe_data": get_rfe_by_id(stored_rfe_id),
                "rfe_docs": get_rfe_documents(stored_rfe_id),
                "communication_history": get_communication_history(stored_rfe_id),
            }
        )

    return templates.TemplateResponse(
        "response.html",
        build_context(request, **context_kwargs),
    )
