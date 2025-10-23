import pytest
from flask import Flask
from models import db, Task
from datetime import date

@pytest.fixture
def client():
    # Create a new Flask app for testing with in-memory database
    app = Flask(__name__)
    app.config['TESTING'] = True
    app.config['SECRET_KEY'] = 'test-secret'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Initialize db with this test app
    db.init_app(app)
    
    with app.app_context():
        # Import routes after db is initialized
        from app import index, add_task, move_task, complete_task, toggle_auto_promote
        app.add_url_rule('/', 'index', index)
        app.add_url_rule('/add', 'add_task', add_task, methods=['POST'])
        app.add_url_rule('/move/<int:id>', 'move_task', move_task, methods=['POST'])
        app.add_url_rule('/complete/<int:id>', 'complete_task', complete_task, methods=['POST'])
        app.add_url_rule('/toggle_auto_promote', 'toggle_auto_promote', toggle_auto_promote, methods=['POST'])
        
        db.create_all()
        yield app.test_client()

def test_add_task_backlog(client):
    resp = client.post('/add', data={'title': 'test backlog', 'due_date': ''}, follow_redirects=True)
    assert resp.status_code == 200
    page = resp.get_data(as_text=True)
    assert 'test backlog' in page

def test_add_task_today(client):
    today = date.today().isoformat()
    resp = client.post('/add', data={'title': 'test today', 'due_date': today}, follow_redirects=True)
    assert resp.status_code == 200
    page = resp.get_data(as_text=True)
    assert 'test today' in page

def test_move_to_today(client):
    # create backlog task
    with client.application.app_context():
        t = Task(title='move me', due_date=None)
        db.session.add(t)
        db.session.commit()
        tid = t.id
    resp = client.post(f'/move/{tid}', data={'action': 'to_today'}, follow_redirects=True)
    assert resp.status_code == 200
    page = resp.get_data(as_text=True)
    assert 'move me' in page

def test_complete_task(client):
    # create a today task
    today = date.today()
    with client.application.app_context():
        t = Task(title='complete me', due_date=today, completed=False)
        db.session.add(t)
        db.session.commit()
        tid = t.id
    # mark it complete
    resp = client.post(f'/complete/{tid}', data={'action': 'complete'}, follow_redirects=True)
    assert resp.status_code == 200
    page = resp.get_data(as_text=True)
    # should show strikethrough
    assert '<del>complete me</del>' in page


def test_auto_promote_toggle_and_add(client):
    # Initially off: adding without due_date keeps in backlog
    resp = client.post('/add', data={'title': 'backlog by default', 'due_date': ''}, follow_redirects=True)
    assert resp.status_code == 200
    page = resp.get_data(as_text=True)
    assert 'backlog by default' in page

    # Turn on auto-promote
    resp = client.post('/toggle_auto_promote', data={'enabled': '1'}, follow_redirects=True)
    assert resp.status_code == 200

    # Adding without date should go to today
    resp = client.post('/add', data={'title': 'should be today', 'due_date': ''}, follow_redirects=True)
    assert resp.status_code == 200
    page = resp.get_data(as_text=True)
    assert 'should be today' in page

