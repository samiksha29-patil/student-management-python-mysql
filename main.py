import mysql.connector
#connet to mysql
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="123450",
    database="student_db"
)
cursor=conn.cursor()

#create students table
cursor.execute(""" 
               CREATE TABLE IF NOT EXISTS students(
               student_id INT AUTO_INCREMENT primary key,
               name varchar(100),
               gender varchar(10),
               python_marks INT,
               sql_marks INT,
               percentage FLOAT
               )
            """)

#create student
def create_student(name,gender,python_marks,sql_marks):
    total_obtained=python_marks+sql_marks
    percentage=(total_obtained/200)*100
    sql="""INSERT INTO students(name,gender,python_marks,sql_marks,percentage)
    VALUES(%s,%s,%s,%s,%s)
    """
    values=(name,gender,python_marks,sql_marks,percentage)
    cursor.execute(sql,values)
    conn.commit()
    print("student record added successfully.")

#display all students
def read_student():
    cursor.execute("SELECT * FROM students")
    for student in cursor.fetchall():
        print(student)

def update_student(student_id,python_marks,percentage,sql_marks):
    sql="""
        UPDATE students
        SET python_marks=%s,sql_marks=%s,percentage=%s
        WHERE student_id=%s
    """
    values=(python_marks,sql_marks,percentage,student_id)
    cursor.execute(sql,values)
    conn.commit()
    print("Student record updated")

#Delete student
def delete_student(student_id):
    sql="DELETE FROM students WHERE student_id=%s"
    cursor.execute(sql,(student_id,))
    conn.commit()
    print("Student record deleted.")

#main function
if __name__=="__main__":
    while True:
        print("\n--- Stuent Management System ---")
        print("1.ADD Student")
        print("2.View Students")
        print("3.Update Student Marks")
        print("4.Delete Student")
        print("5.Exit")
    
        choice=input("enter your choice")

        if choice=="1":
            name=input("Enter student name:")
            gender=input("Enter gender(Male/Female):")
            python_marks=int(input("Enter python marks(out of 100):"))
            sql_marks=int(input("Enter SQL marks (out of 100):"))
            create_student(name,gender,python_marks,sql_marks)

        elif choice=="2":
            read_student()
        
        elif choice=="3":
            student_id = int(input("Enter student ID to update: "))
            name=input("Enter student name:")
            python_marks=int(input("Enter python marks(out of 100):"))
            sql_marks=int(input("Enter SQL marks (out of 100):"))
            percentage = (python_marks + sql_marks) / 200 * 100
            update_student(student_id, python_marks, percentage, sql_marks)

        elif choice=="4":
            student_id=int(input("Enter student ID to delete:"))
            delete_student(student_id)

        elif choice=='5':
            print("Exiting program")
            break
        else:
            print("Invalid choice.Try again.")
#close connection & cursor
cursor.close()
conn.close()
