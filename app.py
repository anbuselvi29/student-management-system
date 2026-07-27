from flask import Flask, render_template, request, redirect, session, flash
import sqlite3

app = Flask(__name__)
app.secret_key = "student_management_2026"
DATABASE = "student_new.db"


# ================= DATABASE CONNECTION =================

def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# ================= CREATE DATABASE =================

def create_database():

    conn = get_connection()

    conn.execute("""
    CREATE TABLE IF NOT EXISTS students(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        name TEXT NOT NULL,
        rollno TEXT NOT NULL,
        department TEXT NOT NULL,
        year TEXT NOT NULL,
        gender TEXT NOT NULL,
        phone TEXT NOT NULL,
        email TEXT NOT NULL,
        address TEXT NOT NULL,

        photo TEXT,
        dob TEXT,
        blood_group TEXT,
        parent_name TEXT,
        parent_phone TEXT

    )
    """)

    conn.commit()
    conn.close()


create_database()


# ================= LOGIN =================

@app.route("/", methods=["GET","POST"])
def login():

    if "user" in session:
        return redirect("/home")

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if username == "admin" and password == "admin123":

            session["user"] = username
            return redirect("/home")

        else:
            flash("Invalid Username or Password")

    return render_template("login.html")


# ================= HOME =================

@app.route("/home")
def home():

    if "user" not in session:
        return redirect("/")

    conn = get_connection()

    students = conn.execute(
        "SELECT * FROM students ORDER BY id DESC"
    ).fetchall()

    total_students = conn.execute(
        "SELECT COUNT(*) FROM students"
    ).fetchone()[0]

    total_boys = conn.execute(
        "SELECT COUNT(*) FROM students WHERE gender='Male'"
    ).fetchone()[0]

    total_girls = conn.execute(
        "SELECT COUNT(*) FROM students WHERE gender='Female'"
    ).fetchone()[0]

    conn.close()

    return render_template(
        "index.html",
        students=students,
        total_students=total_students,
        total_boys=total_boys,
        total_girls=total_girls
    )


# ================= ADD STUDENT =================

@app.route("/add", methods=["POST"])
def add_student():

    if "user" not in session:
        return redirect("/")

    name = request.form["name"]
    rollno = request.form["rollno"]
    department = request.form["department"]
    year = request.form["year"]
    gender = request.form["gender"]
    phone = request.form["phone"]
    email = request.form["email"]
    address = request.form["address"]

    photo = request.form["photo"]
    dob = request.form["dob"]
    blood_group = request.form["blood_group"]
    parent_name = request.form["parent_name"]
    parent_phone = request.form["parent_phone"]

    conn = get_connection()

    conn.execute("""
    INSERT INTO students
    (
        name,
        rollno,
        department,
        year,
        gender,
        phone,
        email,
        address,
        photo,
        dob,
        blood_group,
        parent_name,
        parent_phone
    )

    VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)
    """,
    (
        name,
        rollno,
        department,
        year,
        gender,
        phone,
        email,
        address,
        photo,
        dob,
        blood_group,
        parent_name,
        parent_phone
    ))

    conn.commit()
    conn.close()

    return redirect("/home")
# ================= SEARCH STUDENT =================

@app.route("/search")
def search():

    if "user" not in session:
        return redirect("/")

    keyword = request.args.get("keyword", "")

    conn = get_connection()

    students = conn.execute("""
    SELECT * FROM students
    WHERE
        name LIKE ?
        OR rollno LIKE ?
        OR department LIKE ?
        OR year LIKE ?
        OR blood_group LIKE ?
        OR parent_name LIKE ?
    """,
    (
        "%" + keyword + "%",
        "%" + keyword + "%",
        "%" + keyword + "%",
        "%" + keyword + "%",
        "%" + keyword + "%",
        "%" + keyword + "%"
    )).fetchall()

    total_students = len(students)

    total_boys = sum(1 for s in students if s["gender"] == "Male")
    total_girls = sum(1 for s in students if s["gender"] == "Female")

    conn.close()

    return render_template(
        "index.html",
        students=students,
        total_students=total_students,
        total_boys=total_boys,
        total_girls=total_girls
    )


# ================= DELETE STUDENT =================

@app.route("/delete/<int:id>")
def delete_student(id):

    if "user" not in session:
        return redirect("/")

    conn = get_connection()

    conn.execute(
        "DELETE FROM students WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/home")


# ================= EDIT STUDENT =================

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_student(id):

    if "user" not in session:
        return redirect("/")

    conn = get_connection()

    if request.method == "POST":

        name = request.form["name"]
        rollno = request.form["rollno"]
        department = request.form["department"]
        year = request.form["year"]
        gender = request.form["gender"]
        phone = request.form["phone"]
        email = request.form["email"]
        address = request.form["address"]

        photo = request.form["photo"]
        dob = request.form["dob"]
        blood_group = request.form["blood_group"]
        parent_name = request.form["parent_name"]
        parent_phone = request.form["parent_phone"]

        conn.execute("""
        UPDATE students
        SET
            name=?,
            rollno=?,
            department=?,
            year=?,
            gender=?,
            phone=?,
            email=?,
            address=?,
            photo=?,
            dob=?,
            blood_group=?,
            parent_name=?,
            parent_phone=?
        WHERE id=?
        """,
        (
            name,
            rollno,
            department,
            year,
            gender,
            phone,
            email,
            address,
            photo,
            dob,
            blood_group,
            parent_name,
            parent_phone,
            id
        ))

        conn.commit()
        conn.close()

        return redirect("/home")

    student = conn.execute(
        "SELECT * FROM students WHERE id=?",
        (id,)
    ).fetchone()

    conn.close()

    return render_template(
        "edit.html",
        student=student
    )


# ================= LOGOUT =================

@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")


# ================= RUN APP =================

if __name__ == "__main__":
    app.run(debug=True, port=5001)