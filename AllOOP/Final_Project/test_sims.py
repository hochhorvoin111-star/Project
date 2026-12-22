"""Run:  python -m unittest test_sims -v"""

import os
import tempfile
import unittest

from exceptions import *
from models import BaseEntity, Grade, Student
from school import School, linear_search, bubble_sort


def make_school():
    s = School()
    s.add_department("CS", "Computer Science")
    s.add_course("CS101", "Programming", 3, 2, "CS")
    s.add_student("S0001", "Dara", "2004-05-17", "CS")
    s.add_student("S0002", "Mony", "2003-01-02", "CS")
    s.add_student("S0003", "Vireak", "2002-02-02", "CS")
    return s


def give_scores(s, sid, a, m, f):
    s.record_score(sid, "CS101", "assignment", a)
    s.record_score(sid, "CS101", "midterm", m)
    s.record_score(sid, "CS101", "final", f)


class TestModels(unittest.TestCase):
    def test_abstract_class_cannot_be_used(self):
        with self.assertRaises(TypeError):
            BaseEntity()

    def test_bad_name_and_date(self):
        for name in ("", "A", "Dara1"):
            with self.assertRaises(ValidationError):
                Student("S0001", name, "2004-05-17", "CS")
        for date in ("2004-02-30", "17-05-2004", "2999-01-01"):
            with self.assertRaises(ValidationError):
                Student("S0001", "Dara", date, "CS")

    def test_score_rules(self):
        g = Grade("CS101", 3)
        self.assertIsNone(g.total())                    # missing is not zero
        for bad in ("abc", -1, 101):
            with self.assertRaises(ValidationError):
                g.set_score("final", bad)
        g.set_score("assignment", 80); g.set_score("midterm", 70); g.set_score("final", 90)
        self.assertEqual(g.total(), 82.0)               # 16 + 21 + 45

    def test_grade_points(self):
        self.assertEqual(Grade.score_to_point(85), 4.0)
        self.assertEqual(Grade.score_to_point(50), 1.0)
        self.assertEqual(Grade.score_to_point(49.9), 0.0)

    def test_gpa_uses_credits(self):
        st = Student("S0001", "Dara", "2004-05-17", "CS")
        st.enroll("CS101", 3); st.enroll("CS102", 1)
        self.assertIsNone(st.gpa())
        for code, score in (("CS101", 90), ("CS102", 50)):
            for kind in ("assignment", "midterm", "final"):
                st.grades[code].set_score(kind, score)
        self.assertEqual(st.gpa(), 3.25)                # (4*3 + 1*1) / 4

    def test_attendance(self):
        st = Student("S0001", "Dara", "2004-05-17", "CS")
        st.enroll("CS101", 3)
        self.assertIsNone(st.attendance_percent("CS101"))
        st.record_attendance("CS101", "Present"); st.record_attendance("CS101", "Absent")
        self.assertEqual(st.attendance_percent("CS101"), 50.0)


class TestSchool(unittest.TestCase):
    def setUp(self):
        self.s = make_school()

    def test_duplicate_and_not_found(self):
        with self.assertRaises(DuplicateError):
            self.s.add_student("S0001", "Other", "2004-01-01", "CS")
        with self.assertRaises(NotFoundError):
            self.s.add_student("S0009", "Other", "2004-01-01", "XX")
        with self.assertRaises(NotFoundError):
            self.s.get(self.s.students, "S9999", "Student")

    def test_course_full_and_private_list(self):
        self.s.enrol("S0001", "CS101"); self.s.enrol("S0002", "CS101")
        with self.assertRaises(EnrollmentError):
            self.s.enrol("S0003", "CS101")               # capacity is 2
        self.s.courses["CS101"].students.append("S0099") # changes a copy only
        self.assertEqual(len(self.s.courses["CS101"].students), 2)

    def test_delete_student_leaves_course(self):
        self.s.enrol("S0001", "CS101")
        self.s.delete_student("S0001")
        self.assertEqual(self.s.courses["CS101"].students, [])

    def test_update_name_error_keeps_old_name(self):
        with self.assertRaises(ValidationError):
            self.s.update_student_name("S0001", "123")
        self.assertEqual(self.s.students["S0001"].name, "Dara")

    def test_search_and_sort(self):
        self.assertEqual(len(self.s.search_students("dar")), 1)
        self.assertEqual(self.s.search_students(""), [])
        names = [x.name for x in self.s.list_students("name", True)]
        self.assertEqual(names, ["Vireak", "Mony", "Dara"])
        self.assertEqual(bubble_sort([], "name"), [])

    def test_ranking_puts_no_gpa_last(self):
        self.s.enrol("S0001", "CS101"); self.s.enrol("S0002", "CS101")
        give_scores(self.s, "S0001", 50, 50, 50)
        give_scores(self.s, "S0002", 90, 90, 90)
        ranking = self.s.ranking()
        self.assertIn("Mony", ranking[0])
        self.assertIn("Vireak", ranking[2])

    def test_report(self):
        self.s.enrol("S0001", "CS101")
        give_scores(self.s, "S0001", 100, 100, 100)
        self.assertIn("Average 100.0", self.s.course_report("CS101"))


class TestFiles(unittest.TestCase):
    def test_save_and_load(self):
        s = make_school()
        s.enrol("S0001", "CS101"); give_scores(s, "S0001", 80, 70, 90)
        s.record_attendance("S0001", "CS101", "present")
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "data.json")
            s.save(path)
            t = School(); t.load(path)
            self.assertEqual(t.students["S0001"].gpa(), 3.5)
            self.assertEqual(t.students["S0001"].attendance_percent("CS101"), 100.0)
            self.assertEqual(t.courses["CS101"].students, ["S0001"])

    def test_missing_and_damaged_file(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "x.json")
            with self.assertRaises(FileError):
                School().load(path)
            with open(path, "w") as f:
                f.write("{broken")
            with self.assertRaises(FileError):
                School().load(path)


if __name__ == "__main__":
    unittest.main()
