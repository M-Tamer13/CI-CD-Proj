import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_index(client):
    response = client.get('/')
    assert response.status_code == 200

def test_add_todo(client):
    response = client.post('/add', data={'text': 'Buy milk'})
    assert response.status_code == 302

def test_delete_todo(client):
    client.post('/add', data={'text': 'Buy milk'})
    response = client.post('/delete/1')
    assert response.status_code == 302

def test_toggle_todo(client):
    client.post('/add', data={'text': 'Buy milk'})
    response = client.post('/toggle/1')
    assert response.status_code == 302