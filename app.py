from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

# Database connection
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="testdataset",
        port=3307
    )

# Home Page (Read)
@app.route('/')
def index():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students ORDER BY rollno ASC")
    rows = cursor.fetchall()
    conn.close()
    return render_template("index.html", students=rows)

# Add Student (Create)
@app.route('/add', methods=['GET', 'POST'])
def add_student():
    if request.method == "POST":
        rollno = request.form['rollno']
        name = request.form['name']
        marks = request.form['marks']

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO students (rollno, name, marks) VALUES (%s, %s, %s)", 
                       (rollno, name, marks))
        conn.commit()
        conn.close()
        return redirect('/')
    return render_template("add.html")

# Update Student (Update)
@app.route('/update/<int:rollno>', methods=['GET', 'POST'])
def update_student(rollno):
    conn = get_connection()
    cursor = conn.cursor()

    if request.method == "POST":
        new_marks = request.form['marks']
        cursor.execute("UPDATE students SET marks=%s WHERE rollno=%s", (new_marks, rollno))
        conn.commit()
        conn.close()
        return redirect('/')

    cursor.execute("SELECT * FROM students WHERE rollno=%s", (rollno,))
    student = cursor.fetchone()
    conn.close()
    return render_template("update.html", student=student)

# Delete Student (Delete)
@app.route('/delete/<int:rollno>')
def delete_student(rollno):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE rollno=%s", (rollno,))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == "__main__":
    app.run(debug=True, port=5000)
