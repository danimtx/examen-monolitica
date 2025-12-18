students_db = [
    {"id": 1, "name": "Victor"},
    {"id": 2, "name": "Hugo"},
]
next_id = 3

def get_all_students():
    """Devuelve todos los estudiantes."""
    return students_db

def add_student(name):
    """Añade un nuevo estudiante y lo devuelve."""
    global next_id
    student = {"id": next_id, "name": name}
    students_db.append(student)
    next_id += 1
    return student

def get_student_by_id(student_id):
    """Busca un estudiante por su ID."""
    for student in students_db:
        if student["id"] == student_id:
            return student
    return None

def update_student(student_id, new_name):
    """Actualiza el nombre de un estudiante."""
    student = get_student_by_id(student_id)
    if student:
        student["name"] = new_name
        return True
    return False

def delete_student(student_id):
    """Elimina un estudiante de la lista."""
    global students_db
    initial_len = len(students_db)
    students_db = [s for s in students_db if s["id"] != student_id]
    return len(students_db) < initial_len
