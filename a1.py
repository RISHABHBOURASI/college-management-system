from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

app = Flask(__name__)
CORS(app)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///college.db'
db = SQLAlchemy(app)

# --- Database Models ---
class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50))
    email = db.Column(db.String(50))
    course = db.Column(db.String(50))

class Faculty(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50))
    email = db.Column(db.String(50))
    department = db.Column(db.String(50))

db.create_all()

# --- Student APIs ---
@app.route('/students', methods=['POST'])
def add_student():
    data = request.json
    student = Student(name=data['name'], email=data['email'], course=data['course'])
    db.session.add(student)
    db.session.commit()
    return jsonify({"message": "Student added successfully"})

@app.route('/students', methods=['GET'])
def get_students():
    students = Student.query.all()
    return jsonify([{"id": s.id, "name": s.name, "email": s.email, "course": s.course} for s in students])

# --- Faculty APIs ---
@app.route('/faculty', methods=['POST'])
def add_faculty():
    data = request.json
    faculty = Faculty(name=data['name'], email=data['email'], department=data['department'])
    db.session.add(faculty)
    db.session.commit()
    return jsonify({"message": "Faculty added successfully"})

@app.route('/faculty', methods=['GET'])
def get_faculty():
    faculty = Faculty.query.all()
    return jsonify([{"id": f.id, "name": f.name, "email": f.email, "department": f.department} for f in faculty])

if __name__ == "__main__":
    app.run(debug=True)
