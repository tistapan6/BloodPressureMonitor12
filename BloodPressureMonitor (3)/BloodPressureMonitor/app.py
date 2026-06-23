'''from flask import Flask, render_template, request
import sqlite3
from datetime import datetime

app = Flask(__name__)

# ---------- DATABASE SETUP ----------
def init_db():
    conn = sqlite3.connect("bp.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_name TEXT,
            patient_id TEXT,  
            systolic INTEGER,
            diastolic INTEGER,
            status TEXT,
            time TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

# ---------- HOME PAGE ----------
@app.route("/")
def home():
    return render_template("index.html")

# ---------- RESULT + SAVE DATA ----------
@app.route("/result", methods=["POST"])
def result():
    name = request.form["name"]
    pid = request.form["pid"]
    systolic = int(request.form["systolic"])
    diastolic = int(request.form["diastolic"])

    if systolic < 120 and diastolic < 80:
        status = "Normal"
    elif systolic < 140 or diastolic < 90:
        status = "High (Stage 1)"
    else:
        status = "High (Stage 2)"

    # SAVE TO DATABASE
    conn = sqlite3.connect("bp.db")
    c = conn.cursor()
    c.execute(
        "INSERT INTO readings (patient_name, patient_id, systolic, diastolic, status, time) VALUES (?, ?, ?, ?, ?, ?)",
        (name,pid,systolic, diastolic, status, datetime.now())
    )
    conn.commit()
    conn.close()

    return f"Saved! Your BP status is: {status}"

# ---------- HISTORY PAGE ----------
@app.route("/history")
def history():
    conn = sqlite3.connect("bp.db")
    c = conn.cursor()
    c.execute("SELECT * FROM readings ORDER BY id ASC")
    data = c.fetchall()
    conn.close()

    return render_template("history.html", data=data)

# ---------- RUN APP ----------
if __name__ == "__main__":
    app.run(debug=True)'''
from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__, static_folder="templates/static", template_folder="templates")


# ---------- DATABASE SETUP ----------

def get_db():

    conn = sqlite3.connect(
        "bp.db",
        check_same_thread=False
    )
 
    conn.row_factory = sqlite3.Row

    return conn


conn = get_db()

cursor = conn.cursor()

cursor.execute("""

CREATE TABLE IF NOT EXISTS vitals(

id INTEGER PRIMARY KEY AUTOINCREMENT,

patient_name TEXT,

systolic_pressure INTEGER,

diastolic_pressure INTEGER,

updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

)

""")

conn.commit()


# ---------- HOME PAGE ----------

@app.route("/")
def home():

    return render_template(
        "index.html"
    )


# ---------- GET ALL VITALS ----------

@app.route(
"/api/vitals",
methods=["GET"]
)

def vitals():

    cursor.execute(

    """

    SELECT * FROM vitals

    """

    )

    data = cursor.fetchall()

    result=[]

    for row in data:

        result.append({

        "id":row["id"],

        "patient_name":
        row["patient_name"],

        "systolic_pressure":
        row["systolic_pressure"],

        "diastolic_pressure":
        row["diastolic_pressure"],

        "updated_at":
        row["updated_at"]

        })

    return jsonify(result)



# ---------- SAVE DATA ----------

@app.route(
"/api/vital-update",
methods=["POST"]
)

def save_vitals():

    data=request.json

    patient_name=data[
    "patient_name"
    ]

    systolic=data[
    "systolic_pressure"
    ]

    diastolic=data[
    "diastolic_pressure"
    ]


    cursor.execute(

    """

    INSERT INTO vitals

    (

    patient_name,
    systolic_pressure,
    diastolic_pressure

    )

    VALUES(?,?,?)

    """,

    (

    patient_name,
    systolic,
    diastolic

    )

    )

    conn.commit()

    return jsonify({

    "message":
    "Vitals Saved Successfully"

    })



# ---------- LAST 10 LOGS ----------

@app.route(
"/api/logs",
methods=["GET"]
)

def logs():

    cursor.execute(

    """

    SELECT *

    FROM vitals

    ORDER BY updated_at DESC

    LIMIT 10

    """

    )

    data=cursor.fetchall()

    result=[]

    for row in data:

        result.append({

        "patient_name":
        row["patient_name"],

        "systolic_pressure":
        row["systolic_pressure"],

        "diastolic_pressure":
        row["diastolic_pressure"],

        "updated_at":
        row["updated_at"]

        })

    return jsonify(result)



# ---------- RUN APP ----------

if __name__=="__main__":

    app.run(
    debug=True
    )