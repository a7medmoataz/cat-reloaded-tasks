-- Before Filteration
select s.St_Fname+' '+s.St_Lname as Name, g.Grade from
Student s inner join Stud_Course g
on s.St_Id = g.St_Id
-- After Filteration
where g.Grade between 90 and 100 order by g.Grade desc