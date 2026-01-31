import mysql.connector
db=mysql.connector.connect(host="localhost",user="root",password="System",database="student_db")
cursor=db.cursor()
def add_student():
    name=input("Enter name:")
    marks=int(input("Enter marks:"))
    sql="Insert into student(name,marks)values(%s,%s)"
    cursor.execute(sql,(name,marks))
    db.commit()
    print("Student added successfully")
def view_student():
    cursor.execute("select * from student")
    result=cursor.fetchall()
    print("\n ID  Name Marks")
    for row in result:
        print(row[0],row[1],row[2])

def update_student():
    sid=int(input("Enter id to update:"))
    name=input("Enter new name:")
    marks=int(input("Enter new marks:"))
    sql=("update student set name=%s,marks=%s where id=%s")
    cursor.execute(sql,(name,marks,sid))
    db.commit()
    print("updated successfully")

def delete_student():
    sid=int(input("Enter id to delete:"))
    sql=("Delete from student where id=%s")
    cursor.execute(sql,(sid,))
    db.commit()
    print("Deleted successfully")


def menu():
    while True:
        print("\n 1.Add 2.View 3.Update 4.Delete")
        ch=input("choice:")
        if ch=="1":
            add_student()
        elif ch=="2":
            view_student()
        elif ch=="3":
            update_student()
        elif ch=="4":
            delete_student()
        elif ch=="5":
            break
        else:
            print("invalid choice")
menu()

