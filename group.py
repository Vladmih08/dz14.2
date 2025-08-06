from student import Student

class Group:

    def __init__(self, number):
        self.number = number
        self.group = set()

    def add_student(self, student):
        if len(self.group) >= 10:
            raise Group.Exception_kolvo_studentov("група повна!")
        self.group.add(student)

    def delete_student(self, last_name):
        deleting_student = self.find_student(last_name)
        if deleting_student is not None:
            self.group.remove(deleting_student)

    def find_student(self, last_name):
        for student in self.group:
            if last_name == student.last_name:
                return student
        return None

    def __str__(self):
        all_students = ''
        for student in self.group:
            all_students += str(student) + '\n'
        return f'Number:{self.number}\\n {all_students} '

    class Exception_kolvo_studentov(Exception):
        def __init__(self, message):
            self.message = message
        def __str__(self):
            return self.message
