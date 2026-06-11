from flask import Flask, render_template, request
import os

from parser import extract_resume_data
from db import get_connection

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)


@app.route("/")
def home():

    return render_template(
        "index.html"
    )


@app.route("/upload", methods=["POST"])
def upload():

    file = request.files["resume"]

    if file.filename == "":
        return "No file selected"

    path = os.path.join(
        app.config["UPLOAD_FOLDER"],
        file.filename
    )

    file.save(path)

    data = extract_resume_data(path)

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO candidates
        (name,email,phone,skills,education,linkedin,github,score)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
        """,
        (
            data["name"],
            data["email"],
            data["phone"],
            data["skills"],
            data["education"],
            data["linkedin"],
            data["github"],
            data["score"]
        )
    )

    conn.commit()

    cur.close()

    conn.close()

    return render_template(
        "results.html",
        data=data
    )


@app.route("/candidates")
def candidates():

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        SELECT *
        FROM candidates
        ORDER BY id DESC
        """
    )

    rows = cur.fetchall()

    cur.close()

    conn.close()

    return render_template(
        "candidates.html",
        candidates=rows
    )


if __name__ == "__main__":
    app.run(debug=True)