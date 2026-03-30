"""Route tests for mock RFE endpoints."""

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_list_sections() -> None:
    response = client.get('/api/v1/rfe/rfe_mock_001/sections')

    assert response.status_code == 200
    assert len(response.json()) > 0


def test_ask_question() -> None:
    payload = {'question': 'What is required for technical rollout?', 'section_id': 'sec_2'}
    response = client.post('/api/v1/rfe/rfe_mock_001/ask', json=payload)

    assert response.status_code == 200
    assert 'response_id' in response.json()
