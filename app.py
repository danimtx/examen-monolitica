
from flask import Flask, render_template, request, redirect, url_for
import services

app = Flask(__name__)

@app.route('/')
def index():
    """Página principal que lista los estudiantes."""
    students = services.get_all_students_service()
    return render_template('index.html', students=students)

@app.route('/add', methods=['POST'])
def add():
    """Ruta para añadir un nuevo estudiante."""
    name = request.form.get('name')
    if name:
        services.create_student_service(name)
    return redirect(url_for('index'))

@app.route('/edit/<int:student_id>', methods=['GET', 'POST'])
def edit(student_id):
    """Página para editar un estudiante."""
    student = services.get_student_by_id_service(student_id)
    if not student:
        return redirect(url_for('index'))

    if request.method == 'POST':
        new_name = request.form.get('name')
        services.update_student_service(student_id, new_name)
        return redirect(url_for('index'))
    
    return render_template('edit.html', student=student)

@app.route('/delete/<int:student_id>')
def delete(student_id):
    """Ruta para eliminar un estudiante."""
    services.delete_student_service(student_id)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
