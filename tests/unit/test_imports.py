import pytest

def test_backend_imports():
    from backend.app.main import app
    assert app is not None

def test_frontend_imports():
    from frontend.src.app.page import Home
    assert Home is not None