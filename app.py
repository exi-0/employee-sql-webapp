from flask import Flask, request, render_template_string
import sqlite3

# ----------------------------
# CREATE DATABASE IF NOT EXISTS
# ----------------------------
def init_db():
    conn = sqlite3.connect("employees.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            emp_id INTEGER PRIMARY KEY,
            emp_name TEXT,
            department TEXT,
            salary INTEGER
        )
    """)
    conn.commit()
    conn.close()

init_db()

# ----------------------------
# FLASK APP
# ----------------------------
app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Employee SQL Web App</title>
    <style>
        body { font-family: Arial; margin: 30px; background: #f7f7f7; }
        .header { font-size: 24px; font-weight: bold; }
        .box { background: #fff; padding: 20px; border-radius: 10px; width: 400px; }
        input { width: 100%; padding: 10px; margin: 8px 0; border-radius: 6px; border: 1px solid #aaa; }
        button { padding: 10px; background: #0066ff; color: white; border: none; width: 100%; border-radius: 6px; }
        table { width: 100%; margin-top: 20px; background: #fff; border-radius: 10px; }
        th, td { padding: 10px; border-bottom: 1px solid #ccc; text-align: left; }
    </style>
</head>
<body>

<div class="header">Employee Management SQL Web App</div>

<div class="box">
    <form action="/" method="POST">
        <input type="number" name="emp_id" placeholder="Employee ID" required>
        <input type="text" name="emp_name" placeholder="Employee Name" required>
        <input type="text" name="department" placeholder="Department" required>
        <input type="number" name="salary" placeholder="Salary" required>
        <button>Add Employee</button>
    </form>
</div>

<h3>Employee List</h3>
<table>
<tr>
    <th>ID</th>
    <th>Name</th>
    <th>Department</th>
    <th>Salary</th>
</tr>
{% for emp in employees %}
<tr>
    <td>{{ emp[0] }}</td>
    <td>{{ emp[1] }}</td>
    <td>{{ emp[2] }}</td>
    <td>{{ emp[3] }}</td>
</tr>
{% endfor %}
</table>

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    conn = sqlite3.connect("employees.db")
    cursor = conn.cursor()

    if request.method == "POST":
        cursor.execute(
            "INSERT INTO employees(emp_id, emp_name, department, salary) VALUES (?, ?, ?, ?)",
            (
                request.form["emp_id"],
                request.form["emp_name"],
                request.form["department"],
                request.form["salary"],
            ),
        )
        conn.commit()

    cursor.execute("SELECT * FROM employees")
    employees = cursor.fetchall()
    conn.close()

    return render_template_string(HTML, employees=employees)


if __name__ == "__main__":
    app.run(debug=True)
