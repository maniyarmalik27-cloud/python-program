from flask import Flask, request, jsonify, session, redirect
from flask import render_template_string
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", os.urandom(32))

def db():
    return sqlite3.connect("students.db")

with db() as con:
    con.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT UNIQUE, password TEXT)")
    con.execute("CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY, name TEXT)")

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        with db() as con:
            user = con.execute(
                "SELECT id, password FROM users WHERE username=?",
                (username,)
            ).fetchone()
        if user and check_password_hash(user[1], password):
            session["user"] = user[0]
            return redirect("/dashboard")
        return "Invalid login", 401
    return render_template_string("""
        <h2>Student Management Login</h2>
        <form method="post">
          <input name="username" placeholder="Username" required>
          <input name="password" type="password" placeholder="Password" required>
          <button>Login</button>
        </form>
    """)

@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/")
    return render_template_string("""
        <h2>Student Dashboard</h2>
        <form id="form">
          <input id="name" placeholder="Student name" required>
          <button>Add Student</button>
        </form>
        <ul id="list"></ul>
        <a href="/logout">Logout</a>
        <script>
        async function load() {
          const res = await fetch('/api/students');
          const students = await res.json();
          const list = document.getElementById('list');
          list.innerHTML = '';
          students.forEach(s => {
            const li = document.createElement('li');
            li.textContent = s.name + ' ';
            const btn = document.createElement('button');
            btn.textContent = 'Delete';
            btn.onclick = async () => {
              await fetch('/api/students/' + s.id, {method:'DELETE'});
              load();
            };
            li.appendChild(btn);
            list.appendChild(li);
          });
        }
        document.getElementById('form').onsubmit = async e => {
          e.preventDefault();
          await fetch('/api/students', {
            method:'POST',
            headers:{'Content-Type':'application/json'},
            body:JSON.stringify({name:document.getElementById('name').value})
          });
          e.target.reset();
          load();
        };
        load();
        </script>
    """)

@app.route("/api/students", methods=["GET", "POST"])
def students():
    if "user" not in session:
        return jsonify(error="Login required"), 401
    with db() as con:
        if request.method == "POST":
            name = (request.get_json() or {}).get("name", "").strip()
            if not name:
                return jsonify(error="Name required"), 400
            con.execute("INSERT INTO students (name) VALUES (?)", (name,))
            return jsonify(message="Student added"), 201
        rows = con.execute("SELECT id, name FROM students").fetchall()
    return jsonify([{"id": r[0], "name": r[1]} for r in rows])

@app.route("/api/students/<int:id>", methods=["DELETE"])
def delete(id):
    if "user" not in session:
        return jsonify(error="Login required"), 401
    with db() as con:
        con.execute("DELETE FROM students WHERE id=?", (id,))
    return jsonify(message="Student deleted")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    with db() as con:
        con.execute(
            "INSERT OR IGNORE INTO users (username, password) VALUES (?, ?)",
            ("demo", generate_password_hash("demo123"))
        )
    app.run()