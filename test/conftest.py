import pytest
from unittest.mock import MagicMock


@pytest.fixture
def mock_connection():
    """Fixture that creates a properly configured mock connection for testing database models."""
    connection = MagicMock()
    cursor = MagicMock()
    
    # Configure cursor to work with context manager (with statement)
    # When cursor is used as a context manager, __enter__ returns the cursor itself
    cursor.__enter__ = MagicMock(return_value=cursor)
    cursor.__exit__ = MagicMock(return_value=None)
    
    # Configure connection.cursor() to return the cursor mock
    connection.cursor = MagicMock(return_value=cursor)
    connection.commit = MagicMock()
    connection.close = MagicMock()
    
    return connection, cursor
