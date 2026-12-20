""" Practice 3: University Course System """
class TheoryCourse:
    def study_theory(self):
        print("Studying mathematical theory.")


class PracticalCourse:
    def do_practice(self):
        print("Performing practical programming.")


class DataScienceCourse(TheoryCourse, PracticalCourse):
    def course_info(self):
        print("Course : Data Science")


# Create an object and call all methods
course = DataScienceCourse()
course.study_theory()     # inherited from TheoryCourse
course.do_practice()      # inherited from PracticalCourse
course.course_info()      # defined in DataScienceCourse