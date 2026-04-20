import os
from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Heroku provides the DATABASE_URL environment variable. 
# If it doesn't exist (like on your local PC), it falls back to a local SQLite file.
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///local_portfolio.db')
if app.config['SQLALCHEMY_DATABASE_URI'].startswith("postgres://"):
    app.config['SQLALCHEMY_DATABASE_URI'] = app.config['SQLALCHEMY_DATABASE_URI'].replace("postgres://", "postgresql://", 1)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# --- Database Models ---
class Message(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    message = db.Column(db.Text, nullable=False)

# Initialize Database
with app.app_context():
    db.create_all()

# --- Hardcoded Project Data (Could also be moved to DB later) ---
projects_db = [
    {
        "title": "Hostel Complaint Management System", 
        "tech": "HTML, CSS, JavaScript", 
        "category": "web", 
        "desc": "A multi-page interface featuring an announcement ticker and emergency contact page."
    },
    {
        "title": "AI Image Generation Gallery", 
        "tech": "Prompt Engineering", 
        "category": "ai", 
        "desc": "A collection of highly detailed, cinematic, and stylized Ghibli-aesthetic photo renders."
    },
    {
        "title": "Linear Algebra Study Tool", 
        "tech": "Python", 
        "category": "engineering", 
        "desc": "Algorithmic solver for subspaces, dimension, and basis vectors."
    }
]

@app.route('/')
def home():
    success = request.args.get('success')
    return render_template('index.html', projects=projects_db, success_msg=success)

@app.route('/contact', methods=['POST'])
def contact():
    name = request.form.get('name')
    email = request.form.get('email')
    message_text = request.form.get('message')
    
    # Save to PostgreSQL (or local SQLite)
    new_message = Message(name=name, email=email, message=message_text)
    db.session.add(new_message)
    db.session.commit()
    
    return redirect(url_for('home', success="Message secured in database! I will reach out soon."))

if __name__ == '__main__':
    app.run(debug=True)