import mysql.connector

mysqldb = mysql.connector.connect(
    host="localhost",     # use same as phpMyAdmin
    user="root",
    password="",          # or your root password if set
    database="testdataset",
    port=3307             # <-- IMPORTANT
)

print("✅ Connection successful!")

mysqlcursor = mysqldb.cursor()
# mysqlcursor.execute("""
#     CREATE TABLE IF NOT EXISTS students (
#         rollno INT,
#         name VARCHAR(30),
#         marks INT
#     )
# """)

print("✅ Table created successfully!")



def insert_student(rollno, name, marks):
    sql = "INSERT INTO students (rollno, name, marks) VALUES (%s,%s,%s)"
    values = (rollno, name, marks)
    mysqlcursor.execute(sql, values)
    mysqldb.commit()
    print("✅ Record inserted successfully!")



def fetch_students():
    mysqlcursor.execute("SELECT * FROM students")
    result = mysqlcursor.fetchall()
    for row in result:
        print(row)




def update_student(rollno,new_marks):
    sql = "UPDATE students SET  marks=%s WHERE rollno=%s"
    values = (new_marks, rollno)
    mysqlcursor.execute(sql, values)
    mysqldb.commit()
    print("✅ Record updated successfully!")



def delete_student(rollno):
    sql = "DELETE FROM students WHERE rollno=%s"
    values = (rollno,)
    mysqlcursor.execute(sql, values)
    mysqldb.commit()
    print("✅ Record deleted successfully!")



insert_student(1, "Hrithik", 95)
insert_student(2, "Dilip", 88)

print("\n Students after insertion:")
fetch_students()

update_student(2, 92)

print("\n Students after update:")
fetch_students()

delete_student(1)

print("\n Students after deletion:")
fetch_students()

mysqldb.close()