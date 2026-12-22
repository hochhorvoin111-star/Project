"""All the classes of the project."""

from abc import ABC, abstractmethod
from datetime import date, datetime

from exceptions import ValidationError, EnrollmentError

WEIGHTS = {"assignment": 0.2, "midterm": 0.3, "final": 0.5}   # total = 100%


# ---------- Abstraction: a class that only says WHAT children must do ----------
class BaseEntity(ABC):
    @abstractmethod
    def info(self):
        """Return one line of text about the object."""

    @abstractmethod
    def to_dict(self):
        """Return a dictionary so we can save it in JSON."""


# ---------- Inheritance: Person is the parent of Student and Teacher ----------
class Person(BaseEntity):
    def __init__(self, person_id, name, birth_date):
        self.person_id = person_id          # public, we never change it
        self.name = name                    # goes through the setter below
        self.birth_date = birth_date        # text like 2004-05-17, checked below

    # Encapsulation: the name is checked every time it is set
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        value = value.strip()
        if len(value) < 2:
            raise ValidationError("Name must have at least 2 characters")
        for letter in value:
            if letter.isdigit():
                raise ValidationError("Name cannot contain numbers")
        self._name = value

    @property
    def birth_date(self):
        return self._birth_date

    @birth_date.setter
    def birth_date(self, value):
        try:
            born = datetime.strptime(value, "%Y-%m-%d").date()
        except ValueError:
            raise ValidationError("Birth date must be a real date like 2004-05-17")
        if born > date.today():
            raise ValidationError("Birth date cannot be in the future")
        self._birth_date = value

    @property
    def age(self):
        born = datetime.strptime(self._birth_date, "%Y-%m-%d").date()
        today = date.today()
        age = today.year - born.year
        if (today.month, today.day) < (born.month, born.day):
            age = age - 1                   # birthday has not come yet this year
        return age

    def info(self):
        return f"{self.person_id} | {self._name} | age {self.age}"

    def to_dict(self):
        return {"id": self.person_id, "name": self._name, "birth_date": self._birth_date}


class Teacher(Person):
    def __init__(self, person_id, name, birth_date, department_code):
        super().__init__(person_id, name, birth_date)
        self.department_code = department_code

    # Polymorphism: same method name as Person, different result
    def info(self):
        return "Teacher | " + super().info() + f" | {self.department_code}"

    def to_dict(self):
        data = super().to_dict()
        data["department_code"] = self.department_code
        return data


# ---------- Grade: the scores of ONE student in ONE course ----------
class Grade:
    def __init__(self, course_code, credits):
        self.course_code = course_code
        self.credits = credits
        self.scores = {"assignment": None, "midterm": None, "final": None}  # None = not entered

    def set_score(self, kind, value):
        if kind not in self.scores:
            raise ValidationError("Score type must be assignment, midterm or final")
        try:
            value = float(value)
        except ValueError:
            raise ValidationError("Score must be a number")
        if value < 0 or value > 100:
            raise ValidationError("Score must be from 0 to 100")
        self.scores[kind] = value

    def total(self):
        """Weighted total. If one score is missing the result is None (NOT zero)."""
        total = 0
        for kind in WEIGHTS:
            if self.scores[kind] is None:
                return None
            total = total + self.scores[kind] * WEIGHTS[kind]
        return round(total, 2)

    @staticmethod                           # static method: needs no object
    def score_to_point(score):
        if score >= 85: return 4.0
        if score >= 80: return 3.5
        if score >= 75: return 3.0
        if score >= 70: return 2.5
        if score >= 65: return 2.0
        if score >= 60: return 1.5
        if score >= 50: return 1.0
        return 0.0

    def to_dict(self):
        return {"course_code": self.course_code, "credits": self.credits, "scores": self.scores}


# ---------- Student: Composition = a Student HAS Grade objects ----------
class Student(Person):
    def __init__(self, person_id, name, birth_date, department_code):
        super().__init__(person_id, name, birth_date)
        self.department_code = department_code
        self.grades = {}                    # course code -> Grade
        self.attendance = {}                # course code -> list of "Present" / "Absent"

    def enroll(self, code, credits):
        if code in self.grades:
            raise EnrollmentError("Student is already in " + code)
        self.grades[code] = Grade(code, credits)
        self.attendance[code] = []

    def drop(self, code):
        if code not in self.grades:
            raise EnrollmentError("Student is not in " + code)
        del self.grades[code]
        del self.attendance[code]

    def record_attendance(self, code, status):
        if code not in self.grades:
            raise EnrollmentError("Student is not in " + code)
        if status not in ("Present", "Absent"):
            raise ValidationError("Status must be Present or Absent")
        self.attendance[code].append(status)

    def attendance_percent(self, code):
        days = self.attendance[code]
        if len(days) == 0:
            return None
        return round(days.count("Present") * 100 / len(days), 1)

    def gpa(self):
        """GPA weighted by credits. None if the student has no complete course yet."""
        points = 0
        credits = 0
        for grade in self.grades.values():
            total = grade.total()
            if total is not None:
                points = points + Grade.score_to_point(total) * grade.credits
                credits = credits + grade.credits
        if credits == 0:
            return None
        return round(points / credits, 2)

    def info(self):
        gpa = self.gpa()
        gpa_text = "N/A" if gpa is None else f"{gpa:.2f}"
        return "Student | " + super().info() + f" | {self.department_code} | GPA {gpa_text}"

    def to_dict(self):
        data = super().to_dict()
        data["department_code"] = self.department_code
        data["grades"] = [g.to_dict() for g in self.grades.values()]
        data["attendance"] = self.attendance
        return data


# ---------- Course: Encapsulation with a PRIVATE list ----------
class Course(BaseEntity):
    def __init__(self, code, name, credits, capacity, department_code):
        if credits < 1 or credits > 6:
            raise ValidationError("Credits must be from 1 to 6")
        if capacity < 1:
            raise ValidationError("Capacity must be at least 1")
        self.code = code
        self.name = name
        self.credits = credits
        self.capacity = capacity
        self.department_code = department_code
        self.teacher_id = None
        self.__students = []                # private: only the methods below can change it

    @property
    def students(self):
        return list(self.__students)        # a COPY, so outside code cannot change ours

    def add_student(self, student_id):
        if student_id in self.__students:
            raise EnrollmentError(student_id + " is already in " + self.code)
        if len(self.__students) >= self.capacity:
            raise EnrollmentError(self.code + " is full")
        self.__students.append(student_id)

    def remove_student(self, student_id):
        if student_id not in self.__students:
            raise EnrollmentError(student_id + " is not in " + self.code)
        self.__students.remove(student_id)

    def info(self):
        return (f"{self.code} | {self.name} | {self.credits} credits | "
                f"{len(self.__students)}/{self.capacity} students | teacher: {self.teacher_id}")

    def to_dict(self):
        return {"code": self.code, "name": self.name, "credits": self.credits,
                "capacity": self.capacity, "department_code": self.department_code,
                "teacher_id": self.teacher_id, "students": self.__students}


class Department(BaseEntity):
    def __init__(self, code, name):
        self.code = code
        self.name = name

    def info(self):
        return f"{self.code} | {self.name}"

    def to_dict(self):
        return {"code": self.code, "name": self.name}