from flask import Flask, render_template, request
import os
import sqlite3
from app.scraper.delhi_high_court import fetch_case_data

app = Flask(__name__)

DB_PATH = os.getenv("DB_PATH", "db/court_queries.db")

@app.route("/", methods=["GET", "POST"])
def index():
    data = None
    if request.method == "POST":
        case_type = request.form["case_type"]
        case_number = request.form["case_number"]
        year = request.form["year"]
        data, raw_html = fetch_case_data(case_type, case_number, year)

        # Ensure db directory exists
        os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

        with sqlite3.connect(DB_PATH) as conn:
            conn.execute("CREATE TABLE IF NOT EXISTS queries (type TEXT, number TEXT, year TEXT, raw_html TEXT)")
            conn.execute("INSERT INTO queries VALUES (?, ?, ?, ?)", (case_type, case_number, year, raw_html))
            conn.commit()
    return render_template("index.html", data=data)