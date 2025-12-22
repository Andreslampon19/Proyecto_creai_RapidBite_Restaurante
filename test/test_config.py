import pytest
from src.utils.app import app


@pytest.fixture
def client():
    app.testing = True
    with app.test_client() as client:
        yield client


