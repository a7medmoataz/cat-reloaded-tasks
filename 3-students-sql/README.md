# Students by Grade Range

Task: from the students table (student_id, name, grade), get everyone whose grade is between 90 and 100.

The solution is in query.sql. The important part is BETWEEN, which includes both ends, so 90 and 100 are in the result. I sorted by grade descending so the output comes out in the same order as the example.

I also ran the same idea on a real ITI database I have locally. There the grades sit in Stud_Course, so I joined it with Student to get the name next to the grade. That version is in query-iti-schema.sql, and the screenshots show the result and the database diagram.

Files: query.sql, query-iti-schema.sql, screenshots/