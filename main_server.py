from flask import Flask, render_template, request, redirect
send_from_directory
import sqlite3
from datetime import datetime

app = Flask(__name__)

def get_db():
    return sqlite3.connect("storage.db")

# Student Portal
@app.route('/')
def student_portal():
    return render_template("student_portal.html")
@app.route('/design.css')
def css():
    return send_from_directory('','design.css')

# Submit Complaint
@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    roll = request.form['roll']
    dept = request.form['dept']
    email = request.form['email']
    complaint = request.form['complaint']
    date = datetime.now().strftime("%d-%m-%Y %H:%M")

    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
    INSERT INTO complaints (name, roll, dept, email, complaint, date, status)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (name, roll, dept, email, complaint, date, "Pending"))

    conn.commit()
    conn.close() 
    return "<h2 style='color:green;'>✅ Complaint Submitted Successfully</h2><a href='/'>Go Back</a>"
    

# Admin Login Page
@app.route('/entry')
def entry():
    return render_template("secure_entry.html")

# Admin Check
@app.route('/verify', methods=['POST'])
def verify():
    if request.form['username'] == "Princess" and request.form['password'] == "24013075":
        return redirect('/control')
    return "❌ Invalid Login"

# Control Room (Dashboard)
@app.route('/control')
def control():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM complaints")
    data = cur.fetchall()
    conn.close()
    return render_template("control_room.html", data=data)

# Resolve Complaint
@app.route('/resolve/<int:id>')
def resolve(id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("UPDATE complaints SET status='Resolved' WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect('/control')

# Run
if __name__ == '__main__':
    conn = sqlite3.connect("storage.db")
    cur = conn.cursor()

    cur.execute('''
    CREATE TABLE IF NOT EXISTS complaints (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        roll TEXT,
        dept TEXT,
        email TEXT,
        complaint TEXT,
        date TEXT,
        status TEXT
    )
    ''')

    conn.commit()
    conn.close()

    app.run(debug=True)