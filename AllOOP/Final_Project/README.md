# Student Information Management System (easy version)

Run:   python main.py
Test:  python -m unittest test_sims -v
(Use menu "Save data" to keep your work in data/sims_data.json)

Files
- exceptions.py : our own errors
- models.py     : BaseEntity (abstract), Person, Student, Teacher, Grade, Course, Department
- school.py     : linear_search, bubble_sort, School (add/update/delete/search/sort, GPA, reports, JSON/CSV)
- main.py       : the menu (only file with print/input)
- test_sims.py  : 15 tests
