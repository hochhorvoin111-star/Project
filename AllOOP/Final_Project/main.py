"""The menu. This is the only file that uses print() and input()."""

from exceptions import SIMSError
from school import School

DATA_FILE = "data/sims_data.json"
school = School()


def ask(text):
    return input(text + ": ").strip()


def add_department():
    school.add_department(ask("Department code (e.g. CS)"), ask("Department name"))


def add_teacher():
    school.add_teacher(ask("Teacher ID (e.g. T001)"), ask("Name"),
                       ask("Birth date (YYYY-MM-DD)"), ask("Department code"))


def add_course():
    school.add_course(ask("Course code (e.g. CS101)"), ask("Course name"),
                      ask("Credits (1-6)"), ask("Capacity"), ask("Department code"))


def add_student():
    sid = ask("Student ID (e.g. " + school.next_student_id() + ")")
    school.add_student(sid, ask("Name"), ask("Birth date (YYYY-MM-DD)"), ask("Department code"))


def show(items):
    if not items:
        print("Nothing found")
    for item in items:
        print(" ", item.info())


def list_students():
    sort_by = ask("Sort by (person_id / name / age / gpa)")
    show(school.list_students(sort_by, ask("Biggest first? (y/n)").lower() == "y"))


def save():
    school.save(DATA_FILE)
    print("Saved")


# (menu text, function to run)
MENU = [
    ("Add department", add_department),
    ("Add teacher", add_teacher),
    ("Add course", add_course),
    ("Assign teacher to course", lambda: school.assign_teacher(ask("Teacher ID"), ask("Course code"))),
    ("Add student", add_student),
    ("Update student name", lambda: school.update_student_name(ask("Student ID"), ask("New name"))),
    ("Delete student", lambda: school.delete_student(ask("Student ID"))),
    ("Search students", lambda: show(school.search_students(ask("Name or ID")))),
    ("List students (sorted)", list_students),
    ("List courses", lambda: show(school.courses.values())),
    ("Enrol student in course", lambda: school.enrol(ask("Student ID"), ask("Course code"))),
    ("Drop student from course", lambda: school.drop(ask("Student ID"), ask("Course code"))),
    ("Record score", lambda: school.record_score(ask("Student ID"), ask("Course code"),
                                                 ask("Type (assignment/midterm/final)"), ask("Score 0-100"))),
    ("Record attendance", lambda: school.record_attendance(ask("Student ID"), ask("Course code"),
                                                           ask("Present or Absent"))),
    ("Student transcript", lambda: print(school.transcript(ask("Student ID")))),
    ("Course report", lambda: print(school.course_report(ask("Course code")))),
    ("Ranking by GPA", lambda: print("\n".join(school.ranking()))),
    ("Export students to CSV", lambda: school.export_csv("data/students.csv")),
    ("Save data", save),
    ("Load data", lambda: school.load(DATA_FILE)),
]


def main():
    try:
        school.load(DATA_FILE)
        print("Data loaded")
    except SIMSError as e:
        print("Starting with empty data:", e)
    while True:
        print("\n=== Student Information Management System ===")
        for number, (text, _function) in enumerate(MENU, 1):
            print(f"{number}. {text}")
        print("0. Exit")
        try:
            choice = input("Choose: ").strip()
            if choice == "0":
                break
            if choice.isdigit() and 1 <= int(choice) <= len(MENU):
                MENU[int(choice) - 1][1]()
            else:
                print("Please choose a number from the menu")
        except SIMSError as e:                  # our own errors: show the message
            print("Error:", e)
        except EOFError:                        # Ctrl+D
            break
    print("Goodbye! (Use 'Save data' before exit to keep your work)")


main()