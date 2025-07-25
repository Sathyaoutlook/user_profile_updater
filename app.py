# your previous imports and app setup...
from flask import Flask, render_template, request, jsonify, flash, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100))

@app.route('/')
def index():
    user = User.query.first()
    return render_template('index.html', user=user)

@app.route('/api/user/<int:id>', methods=['PUT'])
def update_user(id):
    data = request.json
    user = User.query.get_or_404(id)
    user.name = data.get('name', user.name)
    user.email = data.get('email', user.email)
    db.session.commit()
    return jsonify({'message': 'Profile updated successfully'})

# ✅ Create tables if not already created
with app.app_context():
    db.create_all()
    if not User.query.first():
        db.session.add(User(name='John Doe', email='john@example.com'))
        db.session.commit()

if __name__ == '__main__':
    app.run(debug=True)
