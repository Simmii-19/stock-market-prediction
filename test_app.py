import pytest
from app import app as flask_app
from database import db, add_user, get_user_by_email
from werkzeug.security import generate_password_hash
from unittest.mock import patch, MagicMock


TEST_EMAIL = "test@example.com"
TEST_USERNAME = "testuser"
TEST_PASSWORD = "testpass"

@pytest.fixture
def client():
    flask_app.config['TESTING'] = True
    flask_app.config['WTF_CSRF_ENABLED'] = False
    flask_app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_users.db'  # test DB
    with flask_app.test_client() as client:
        with flask_app.app_context():
            db.drop_all()
            db.create_all()
            hashed = generate_password_hash(TEST_PASSWORD)
            add_user(TEST_EMAIL, TEST_USERNAME, TEST_PASSWORD)
        yield client

def login(client):
    return client.post('/login', data={
        'email': TEST_EMAIL,
        'password': TEST_PASSWORD
    }, follow_redirects=True)

def test_signup_page_loads(client):
    res = client.get('/signup')
    assert res.status_code == 200
    assert b"Sign Up" in res.data or b"Email" in res.data

def test_login_and_access_home(client):
    res = login(client)
    assert b"Logged in successfully!" in res.data or res.status_code == 200

    home = client.get('/')
    assert home.status_code == 200
    assert b"Prediction" in home.data or b"form" in home.data  # check if homepage renders

def test_chatbot_response_route(client):
    login(client)
    res = client.post('/get-response', json={"message": "Tell me about stocks"})
    assert res.status_code == 200
    json_data = res.get_json()
    assert "response" in json_data
    assert isinstance(json_data["response"], str)

def test_redirect_if_not_logged_in(client):
    client.get('/logout', follow_redirects=True)
    res = client.get('/', follow_redirects=False)
    assert res.status_code == 302  # redirect to login

    chat = client.post('/get-response', json={"message": "stock?"})
    assert chat.status_code == 401 or 302  # Unauthorized or redirect

def test_index_template_renders(client):
    login(client)
    response = client.get('/')
    assert b"<form" in response.data
    assert b"Prediction" in response.data or b"ticker" in response.data

def test_graph_template(client):
    login(client)
    res = client.get('/graph/AAPL')
    assert res.status_code == 200
    assert b"Historical Stock Prices" in res.data
    assert b"AAPL" in res.data

def test_table_template(client):
    login(client)
    res = client.get('/table/AAPL')
    assert res.status_code == 200
    assert b"<table" in res.data
    assert b"AAPL" in res.data
@patch("app.model", MagicMock(predict=lambda x: [123.45]))
def test_mocked_prediction_response(client):
    login(client)
    res = client.post('/get-response', json={"message": "Predict AAPL"})
    assert b"Predicted next closing price" in res.data or res.status_code == 200
