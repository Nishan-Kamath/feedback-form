from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

conn = sqlite3.connect("Feedback.db")
cursor = conn.cursor()

cursor.execute("""
            CREATE TABLE IF NOT EXISTS FEEDBACK(
               ID INTEGER PRIMARY KEY AUTOINCREMENT,
               NAME TEXT,
               EMAIL TEXT,
               RATINGS INTEGER,
               COMMENTS TEXT
            ) 
               """)
conn.commit()
conn.close()

@app.route("/", methods=["POST","GET"])
def index():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        rating = int(request.form.get("rating"))
        comment = request.form.get("comment")

        conn = sqlite3.connect("Feedback.db")
        cursor = conn.cursor()

        cursor.execute("INSERT INTO FEEDBACK(NAME,EMAIL,RATINGS,COMMENTS)VALUES(?,?,?,?)",(name, email, rating, comment))
        conn.commit()
        conn.close()
        return redirect('/submitted')


    return render_template('index.html')


@app.route('/submitted')
def submitted():
    return render_template('feedback_submitted.html')

@app.route('/all_feedback')
def all_feedbacks():
    conn = sqlite3.connect("Feedback.db")
    cursor = conn.cursor()
    feedbacks = cursor.execute("SELECT * FROM FEEDBACK").fetchall()
    conn.close()
    return render_template("view.html", feedbacks=feedbacks)

if __name__ == '__main__':
    app.run(debug=True)