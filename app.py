from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "quizsecret"

def get_db():
    return sqlite3.connect("database.db")

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = request.form["username"]
        pwd = request.form["password"]

        if user == "admin" and pwd == "admin":
            session["role"] = "admin"
            return redirect("/admin")
        else:
            session["role"] = "student"
            return redirect("/quiz")

    return render_template("login.html")

@app.route("/admin", methods=["GET", "POST"])
def admin():
    if request.method == "POST":
        q = request.form["question"]
        o1 = request.form["o1"]
        o2 = request.form["o2"]
        o3 = request.form["o3"]
        o4 = request.form["o4"]
        ans = request.form["ans"]

        db = get_db()
        db.execute("INSERT INTO quiz VALUES (?,?,?,?,?,?)",
                   (q, o1, o2, o3, o4, ans))
        db.commit()

    return render_template("admin.html")

@app.route("/quiz", methods=["GET", "POST"])
def quiz():
    db = get_db()
    cur = db.execute("SELECT * FROM quiz")
    questions = cur.fetchall()

    score = 0
    if request.method == "POST":
        for q in questions:
            if request.form.get(q[0]) == q[5]:
                score += 1
        return render_template("result.html", score=score)

    return render_template("quiz.html", questions=questions)

app.run(debug=True)
