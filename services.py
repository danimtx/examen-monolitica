import repository

def get_all_students_service():
    """Lógica para obtener todos los estudiantes."""
    return repository.get_all_students()

def create_student_service(name):
    """Lógica para crear un estudiante."""
    if not name or len(name.strip()) == 0:
        return None
    return repository.add_student(name)

def get_student_by_id_service(student_id):
    """Lógica para obtener un estudiante por su ID."""
    return repository.get_student_by_id(student_id)

def update_student_service(student_id, new_name):
    """Lógica para actualizar un estudiante."""
    if not new_name or len(new_name.strip()) == 0:
        return False
    return repository.update_student(student_id, new_name)

def delete_student_service(student_id):
    """Lógica para eliminar un estudiante."""
    return repository.delete_student(student_id)
