from retrieval.hybrid import HybridRetrievalService


async def test_hybrid_retrieval_stub() -> None:
    service = HybridRetrievalService()
    results = await service.retrieve("security requirements")

    assert len(results) >= 1
