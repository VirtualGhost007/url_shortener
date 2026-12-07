from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_create_link():
    response = client.post("/links", json= {'url':'https://www.google.com/?client=safari'})
    assert response.status_code == 201
    assert "short_url" in response.json()

def test_redirect():
    code = client.post('/links', json= {'url': 'https://www.google.com/?client=safari'})
    short_code = code.json()["short_url"].rsplit("/", 1)[-1]
    response = client.get(f'/{short_code}', follow_redirects= False)
    assert response.status_code == 302
    assert response.headers['location'] == 'https://www.google.com/?client=safari'

def test_invalid():
    response = client.get('/trial', follow_redirects=False)
    assert response.status_code == 404
    assert response.json()['detail'] == 'Code is invalid'


