

import mysql.connector
class StudentListCreateRetrieveUpdateDelete:
    def __init__(self):
        self.connection=mysql.connector.connect(user="root", password="Root", host="localhost", database="student_db")
        self.cursor=self.connection.cursor()
    def list(self):
        query='select*from students'
        self.cursor.execute(query)
        records=self.cursor.fetchall()
        if records:
            for rows in records:
                print(rows)
        else:
            print("no records")
    def create(self,student_id,name,age,course,mark):
        query = "insert into students(student_id,name,age,course,mark) values(%s,%s,%s,%s,%s)"
        data = (student_id,name,age,course,mark)
        self.cursor.execute(query,data)
        self.connection.commit()
        print("created")
    def retrieve(self,id):
        query="select * from students where student_id=%s"
        data=(id,)
        self.cursor.execute(query,data)
        records=self.cursor.fetchone()
        if records:
            print(records)
        else:
            print("not found")
    def update(self,id,mark):
        query='update students set mark=%s where student_id=%s'
        data=(mark,id)
        self.cursor.execute(query,data)
        self.connection.commit()
        print("updted successfully")
    def delete(self,id):
        query="delete from students where student_id=%s"
        data=(id,)
        self.cursor.execute(query,data)
        self.connection.commit()
        if self.cursor.rowcount>0:
            print("deleted")
        else:
            print("no records")
    def above_80(self):
        query = "select name,mark from students where mark>80"
        self.cursor.execute(query)
        records = self.cursor.fetchall()
        if records:
            for row in records:
                print(row)
        else:
            print("no records")
    def count_course(self):
        query = "select course,count(*) from students group by course"
        self.cursor.execute(query)
        records = self.cursor.fetchall()
        if records:
            for row in records:
                print(row)
        else:
            print("no records")
    def second_highest(self):
        query="select distinct mark from students order by mark desc limit 1 offset 1"
        self.cursor.execute(query)
        records=self.cursor.fetchone()
        if records:
            print("second highest:",records[0])
        else:
            print("no records")
student_instance = StudentListCreateRetrieveUpdateDelete()
while(1):
    print("1. insert student")
    print("2. display all students")
    print("3. search student by id")
    print("4. update student mark")
    print("5. delete student")
    print("6. Display the names and marks of students who scored above 80")
    print("7. Count the number of student")
    print("8. second highest mark")
    print("9. exit")
    ch=int(input("ch:"))
    if ch==1:
        student_id=int(input("student id:"))
        name=input("name:")
        age=int(input("age:"))
        course=input("course:")
        mark=int(input("mark:"))
        student_instance.create(student_id,name,age,course,mark)
    elif ch==2:
        student_instance.list()
    elif ch==3:
        id=int(input("student id:"))
        student_instance.retrieve(id)
    elif ch==4:
        id=int(input("student id:"))
        mark=int(input("new mark:"))
        student_instance.update(id,mark)
    elif ch==5:
        id=int(input("student id:"))
        student_instance.delete(id)
    elif ch==6:
        student_instance.above_80()
    elif ch==7:
        student_instance.count_course()
    elif ch==8:
        student_instance.second_highest()
    else:
        exit()
