from fastapi.testclient import TestClient
from main import app
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from database import Base, get_db

test_engine = create_engine('sqlite:///:memory:', poolclass=StaticPool, connect_args={'check_same_thread': False})
Base.metadata.create_all(bind=test_engine)
TestingSessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=test_engine)

def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db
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

def test_duplicate_url():
    response1 = client.post('/links', json={'url': 'https://www.youtube.com'})
    response2 = client.post('/links', json={'url': 'https://www.youtube.com'})

    assert response1.status_code == 201
    assert response2.status_code == 200
    assert response1.json()['short_url'] == response2.json()['short_url']

def test_delete_link():
    response = client.post('/links', json= {'url': 'https://www.google.com/?client=safari'})
    short_code = response.json()['short_url'].rsplit('/', 1)[-1]

    delete_res = client.delete(f'/links/{short_code}')
    assert delete_res.status_code == 204

    get_res = client.get(f'/{short_code}', follow_redirects=False)
    assert get_res.status_code == 404


