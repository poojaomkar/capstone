import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from surakshasathi.app import create_app  # noqa: E402


@pytest.fixture()
def app(tmp_path):
    return create_app({"DB_PATH": str(tmp_path / "test.db"), "RATE_LIMIT": 0, "TESTING": True})


@pytest.fixture()
def client(app):
    return app.test_client()


@pytest.fixture()
def profile(client):
    r = client.post("/api/profile", json={"name": "Ramesh", "guardian_name": "Anita",
                                          "guardian_phone": "9876500000", "lang": "en"})
    assert r.status_code == 201
    return r.get_json()
