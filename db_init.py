from app import app
from models import db, Task
from datetime import date, timedelta

with app.app_context():
    db.drop_all()
    db.create_all()
    today = date.today()
    db.session.add_all([
        Task(title='Backlog example', due_date=None),
        Task(title='Today example', due_date=today),
        Task(title='Future example', due_date=today + timedelta(days=3)),
    ])
    db.session.commit()
    print("DB created and sample tasks added.")

