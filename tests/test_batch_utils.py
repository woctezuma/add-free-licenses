import asyncio

import src.batch_utils as batch_utils


class FakeResponse:
    def __init__(self, ok=True, result="ok"):
        self.ok = ok
        self.result = result


def run_batch(monkeypatch, ids, ok=True, num_batches=5):
    monkeypatch.setattr(batch_utils, "save_last_updated_timestamp", lambda: None)

    async def fake_addlicense(batch):
        return FakeResponse(ok=ok)

    monkeypatch.setattr(batch_utils, "addlicense", fake_addlicense)
    asyncio.set_event_loop(asyncio.new_event_loop())
    return batch_utils.batch_process(set(ids), num_batches=num_batches)


def test_batch_process_activates_all_ids(monkeypatch):
    result = run_batch(monkeypatch, range(12))
    assert sorted(result) == list(range(12))


def test_batch_process_empty_input(monkeypatch):
    assert run_batch(monkeypatch, []) == []


def test_batch_process_skips_failed_batch(monkeypatch):
    assert run_batch(monkeypatch, range(3), ok=False) == []
