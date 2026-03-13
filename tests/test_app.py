import pytest
import json
from app import create_app


@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


def test_index_page(client):
    """Test that the home page loads successfully."""
    response = client.get('/')
    assert response.status_code == 200
    assert b'Flask' in response.data


def test_about_page(client):
    """Test that the about page loads successfully."""
    response = client.get('/about')
    assert response.status_code == 200


def test_health_endpoint(client):
    """Test the health check endpoint returns correct structure."""
    response = client.get('/health')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['status'] == 'healthy'
    assert 'python_version' in data
    assert 'hostname' in data


def test_404_returns_error(client):
    """Test that unknown routes return 404."""
    response = client.get('/nonexistent-route')
    assert response.status_code == 404
