from ai_engine.orchestrator import AIEngineOrchestrator
from ai_engine.state import EngineState


async def test_orchestrator_runs_mock_nodes() -> None:
    orchestrator = AIEngineOrchestrator()
    result = await orchestrator.run(EngineState(rfe_id="rfe_mock_001", question="What is required?"))

    assert result.draft_response
    assert len(result.evidence_snippets) > 0
