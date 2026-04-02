from datetime import datetime
import logging
from typing import List, Optional
from app.database import get_connection

try:
    from app.services.langchain_agents import run_langchain_agent
    LANGCHAIN_AGENT_ENABLED = True
except Exception:
    LANGCHAIN_AGENT_ENABLED = False


def get_dummy_citations(project_id: Optional[str]) -> List[dict]:
    """Return simple mock citations from project documents."""
    if not project_id:
        return [{"source": "general knowledge", "text": "No project-specific context available for this general question."}]
    conn = get_connection()
    rows = conn.execute(
        "SELECT filename, category FROM uploaded_documents WHERE project_id = ? LIMIT 3",
        (project_id,),
    ).fetchall()
    conn.close()

    if not rows:
        return [
            {"source": "project documents", "text": "No uploaded documents yet."}
        ]

    citations = []
    for row in rows:
        source = row["category"] or "project files"
        citations.append(
            {
                "source": source,
                "text": f"Referenced file: {row['filename']}",
            }
        )
    return citations


def create_mock_response(project_id: Optional[str], question: str) -> dict:
    """Build a beginner-friendly mock QA response or use LangChain when available."""
    if LANGCHAIN_AGENT_ENABLED:
        try:
            return run_langchain_agent(project_id, question)
        except Exception as exc:
            logging.exception("LangChain QA agent failed")

    citations = get_dummy_citations(project_id)
    draft_response = (
        f"This is a mock response for question: '{question}'. "
        "Use this answer as a general-purpose assistant reply and improve it later as needed."
    )
    return {
        "question": question,
        "project_id": project_id,
        "draft_response": draft_response,
        "support_status": "draft",
        "citations": citations,
        "gaps": [
            "No real AI retrieval yet.",
            "No live project context used in this mock response."
        ],
        "confidence": "60%",
        "created_at": datetime.utcnow().isoformat() + "Z",
    }
