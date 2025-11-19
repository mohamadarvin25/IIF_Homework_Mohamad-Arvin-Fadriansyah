from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///students.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Models
class Student(db.Model):
    id       = db.Column(db.Integer, primary_key=True)
    name     = db.Column(db.String(100), nullable=False)
    klass    = db.Column(db.String(50),  nullable=False)
    subjects = db.relationship('Subject',
                               backref='student',
                               cascade='all, delete-orphan')

class Subject(db.Model):
    id         = db.Column(db.Integer, primary_key=True)
    code       = db.Column(db.String(20),  nullable=False)
    name       = db.Column(db.String(100), nullable=False)
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'),
                           nullable=False)

# @app.before_first_request
# def create_tables():
#     db.create_all()

def init_db():
    # Pastikan dibuat di dalam application context
    with app.app_context():
        db.create_all()

# — List all students —
@app.route('/')
def index():
    students = Student.query.all()
    return render_template('index.html', students=students)

# — Create & Edit form —
@app.route('/student/new', methods=['GET', 'POST'])
@app.route('/student/<int:student_id>/edit', methods=['GET', 'POST'])
def student_form(student_id=None):
    student = Student.query.get(student_id) if student_id else None

    if request.method == 'POST':
        # 1) Read basic fields
        name  = request.form['name']
        klass = request.form['klass']

        # 2) Read all posted subjects (parallel lists)
        codes = request.form.getlist('subject_code')
        names = request.form.getlist('subject_name')

        if student is None:
            student = Student(name=name, klass=klass)
            db.session.add(student)
            db.session.flush()  # get student.id
        else:
            student.name  = name
            student.klass = klass
            # wipe old subjects
            student.subjects = []

        # 3) Re-create subjects
        for code, nm in zip(codes, names):
            code = code.strip()
            nm   = nm.strip()
            if code and nm:
                s = Subject(code=code, name=nm, student=student)
                db.session.add(s)

        db.session.commit()
        return redirect(url_for('index'))

    return render_template('form.html', student=student)

# — Delete student —
@app.route('/student/<int:student_id>/delete', methods=['POST'])
def delete_student(student_id):
    s = Student.query.get_or_404(student_id)
    db.session.delete(s)
    db.session.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()            # ← panggil secara manual di sini
    app.run(debug=True)
