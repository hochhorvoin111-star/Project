"""School: keeps all data and does the work. It never uses print() or input()."""

import csv
import json

from exceptions import SIMSError, NotFoundError, DuplicateError, EnrollmentError, ValidationError, FileError
from models import Student, Teacher, Course, Department, Grade


# ---------- searching and sorting (written by hand) ----------
def linear_search(items, attribute, text):
    """Check every item one by one. Keep the ones whose attribute contains the text."""
    text = text.strip().lower()
    found = []
    if text == "":
        return found
    for item in items:
        if text in str(getattr(item, attribute)).lower():
            found.append(item)
    return found


def bubble_sort(items, attribute, biggest_first=False):
    """Compare neighbours and swap them if they are in the wrong order."""
    items = list(items)                     # work on a copy
    for i in range(len(items)):
        for j in range(len(items) - 1 - i):
            a = getattr(items[j], attribute)
            b = getattr(items[j + 1], attribute)
            if callable(a):                 # gpa is a method, so call it
                a, b = a(), b()
            a = -1 if a is None else a      # no GPA counts as lowest
            b = -1 if b is None else b
            if isinstance(a, str):
                a, b = a.lower(), b.lower()
            wrong_order = a < b if biggest_first else a > b
            if wrong_order:
                items[j], items[j + 1] = items[j + 1], items[j]
    return items


class School:
    def __init__(self):
        self.departments = {}               # code -> Department
        self.teachers = {}                  # id -> Teacher
        self.courses = {}                   # code -> Course
        self.students = {}                  # id -> Student

    # ---------- helpers: find or raise an error ----------
    def get(self, table, key, kind):
        key = key.strip().upper()
        if key not in table:
            raise NotFoundError(f"{kind} {key} was not found")
        return table[key]

    def next_student_id(self):
        return "S" + str(len(self.students) + 1).zfill(4)

    # ---------- add ----------
    def add_department(self, code, name):
        code = code.strip().upper()
        if code in self.departments:
            raise DuplicateError("Department " + code + " already exists")
        self.departments[code] = Department(code, name)

    def add_teacher(self, tid, name, birth_date, dept_code):
        tid = tid.strip().upper()
        if tid in self.teachers:
            raise DuplicateError("Teacher " + tid + " already exists")
        dept = self.get(self.departments, dept_code, "Department")
        self.teachers[tid] = Teacher(tid, name, birth_date, dept.code)

    def add_course(self, code, name, credits, capacity, dept_code):
        code = code.strip().upper()
        if code in self.courses:
            raise DuplicateError("Course " + code + " already exists")
        dept = self.get(self.departments, dept_code, "Department")
        try:
            credits, capacity = int(credits), int(capacity)
        except ValueError:
            raise ValidationError("Credits and capacity must be whole numbers")
        self.courses[code] = Course(code, name, credits, capacity, dept.code)

    def assign_teacher(self, tid, code):
        teacher = self.get(self.teachers, tid, "Teacher")
        self.get(self.courses, code, "Course").teacher_id = teacher.person_id

    def add_student(self, sid, name, birth_date, dept_code):
        sid = sid.strip().upper()
        if sid in self.students:
            raise DuplicateError("Student " + sid + " already exists")
        dept = self.get(self.departments, dept_code, "Department")
        self.students[sid] = Student(sid, name, birth_date, dept.code)

    # ---------- update, delete, search, list ----------
    def update_student_name(self, sid, new_name):
        self.get(self.students, sid, "Student").name = new_name

    def delete_student(self, sid):
        student = self.get(self.students, sid, "Student")
        for code in student.grades:                 # leave every course first
            self.courses[code].remove_student(student.person_id)
        del self.students[student.person_id]

    def search_students(self, text):
        by_name = linear_search(self.students.values(), "name", text)
        by_id = linear_search(self.students.values(), "person_id", text)
        return by_name + [s for s in by_id if s not in by_name]

    def list_students(self, sort_by="person_id", biggest_first=False):
        if sort_by not in ("person_id", "name", "age", "gpa"):
            raise ValidationError("Sort by person_id, name, age or gpa")
        return bubble_sort(self.students.values(), sort_by, biggest_first)

    # ---------- enrol, scores, attendance ----------
    def enrol(self, sid, code):
        student = self.get(self.students, sid, "Student")
        course = self.get(self.courses, code, "Course")
        course.add_student(student.person_id)           # may raise: full or duplicate
        student.enroll(course.code, course.credits)

    def drop(self, sid, code):
        student = self.get(self.students, sid, "Student")
        course = self.get(self.courses, code, "Course")
        student.drop(course.code)
        course.remove_student(student.person_id)

    def record_score(self, sid, code, kind, value):
        student = self.get(self.students, sid, "Student")
        code = code.strip().upper()
        if code not in student.grades:
            raise EnrollmentError("Student is not in " + code)
        student.grades[code].set_score(kind.strip().lower(), value)

    def record_attendance(self, sid, code, status):
        student = self.get(self.students, sid, "Student")
        student.record_attendance(code.strip().upper(), status.strip().capitalize())

    # ---------- reports (return text) ----------
    def transcript(self, sid):
        student = self.get(self.students, sid, "Student")
        lines = [student.info()]
        for grade in student.grades.values():
            lines.append(f"  {grade.course_code}: scores {list(grade.scores.values())}"
                         f" total {grade.total()}")
        return "\n".join(lines)

    def course_report(self, code):
        course = self.get(self.courses, code, "Course")
        lines = [course.info()]
        totals = []
        for sid in course.students:
            grade = self.students[sid].grades[course.code]
            lines.append(f"  {sid} {self.students[sid].name}: total {grade.total()}")
            if grade.total() is not None:
                totals.append(grade.total())
        if totals:
            lines.append(f"  Average {sum(totals) / len(totals):.1f}, "
                         f"highest {max(totals)}, lowest {min(totals)}")
        return "\n".join(lines)

    def ranking(self):
        ordered = bubble_sort(self.students.values(), "gpa", biggest_first=True)
        return [f"{rank}. {s.name} - GPA {s.gpa()}" for rank, s in enumerate(ordered, 1)]

    def export_csv(self, path):
        try:
            with open(path, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["ID", "Name", "Age", "Department", "GPA"])
                for s in self.list_students():
                    writer.writerow([s.person_id, s.name, s.age, s.department_code, s.gpa()])
        except OSError:
            raise FileError("Cannot write " + path)

    # ---------- save and load (JSON) ----------
    def save(self, path):
        data = {"departments": [d.to_dict() for d in self.departments.values()],
                "teachers": [t.to_dict() for t in self.teachers.values()],
                "courses": [c.to_dict() for c in self.courses.values()],
                "students": [s.to_dict() for s in self.students.values()]}
        try:
            with open(path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        except OSError:
            raise FileError("Cannot write " + path)

    def load(self, path):
        try:
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
        except FileNotFoundError:
            raise FileError("File " + path + " was not found")
        except json.JSONDecodeError:
            raise FileError("File " + path + " is damaged")
        new = School()                      # build in a new School; replace ours only if all is OK
        try:
            for d in data["departments"]:
                new.add_department(d["code"], d["name"])
            for t in data["teachers"]:
                new.add_teacher(t["id"], t["name"], t["birth_date"], t["department_code"])
            for c in data["courses"]:
                new.add_course(c["code"], c["name"], c["credits"], c["capacity"], c["department_code"])
                new.courses[c["code"]].teacher_id = c["teacher_id"]
            for s in data["students"]:
                new.add_student(s["id"], s["name"], s["birth_date"], s["department_code"])
            for s in data["students"]:
                for g in s["grades"]:
                    new.enrol(s["id"], g["course_code"])
                    for kind, value in g["scores"].items():
                        if value is not None:
                            new.record_score(s["id"], g["course_code"], kind, value)
                for code, days in s["attendance"].items():
                    for day in days:
                        new.record_attendance(s["id"], code, day)
        except (KeyError, TypeError, SIMSError) as e:
            raise FileError("Data file has wrong content: " + str(e))
        self.departments, self.teachers = new.departments, new.teachers
        self.courses, self.students = new.courses, new.students
