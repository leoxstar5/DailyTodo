from flask import Flask, render_template, request, redirect, url_for, session
from models import db, Task
from datetime import date, datetime, timedelta
import os

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tasks.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    # Enable sessions for UI toggle state
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret')
    db.init_app(app)
    return app

app = create_app()

@app.route('/')
def index():
    today = date.today()
    today_tasks = Task.query.filter(Task.due_date == today).order_by(Task.created_at).all()
    future_tasks = Task.query.filter(Task.due_date > today).order_by(Task.due_date).all()
    backlog_tasks = Task.query.filter(Task.due_date == None).order_by(Task.created_at).all()
    auto_promote = bool(session.get('auto_promote', False))
    return render_template(
        'index.html',
        today_tasks=today_tasks,
        future_tasks=future_tasks,
        backlog_tasks=backlog_tasks,
        today=today,
        auto_promote=auto_promote,
    )

@app.route('/add', methods=['POST'])
def add_task():
    title = request.form.get('title', '').strip()
    due_date_str = request.form.get('due_date', '').strip()
    if not title:
        return redirect(url_for('index'))
    due_date = None
    if due_date_str:
        try:
            due_date = datetime.strptime(due_date_str, '%Y-%m-%d').date()
        except ValueError:
            due_date = None
    # Auto-Promote mode: backlog entries (no date) are promoted to Today
    if due_date is None and bool(session.get('auto_promote', False)):
        due_date = date.today()
    t = Task(title=title, due_date=due_date)
    db.session.add(t)
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/move/<int:id>', methods=['POST'])
def move_task(id):
    action = request.form.get('action')
    task = db.session.get(Task, id)
    if not task:
        return "Task not found", 404
    if action == 'to_today':
        task.due_date = date.today()
    elif action == 'to_backlog':
        task.due_date = None
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/toggle_auto_promote', methods=['POST'])
def toggle_auto_promote():
    # Support hidden+checkbox pattern: check any '1' in values
    values = request.form.getlist('enabled')
    enabled = '1' in values or 'true' in values or 'on' in values
    session['auto_promote'] = enabled
    return redirect(url_for('index'))

@app.route('/complete/<int:id>', methods=['POST'])
def complete_task(id):
    action = request.form.get('action')
    task = db.session.get(Task, id)
    if not task:
        return "Task not found", 404
    if action == 'complete':
        task.completed = True
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/init')
def init_db():
    # Dangerous for production. For dev/demo.
    db.drop_all(app=app)
    db.create_all(app=app)
    today = date.today()
    t1 = Task(title='Backlog example', due_date=None)
    t2 = Task(title='Today example', due_date=today)
    t3 = Task(title='Future example', due_date=today + timedelta(days=3))
    db.session.add_all([t1, t2, t3])
    db.session.commit()
    return "DB initialized with sample tasks."

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)

