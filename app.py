from flask import Flask, render_template, request, redirect, url_for, send_from_directory
import csv
import os
from datetime import datetime

app = Flask(__name__)
FILE = "expenses.csv"

# Agar CSV file nahi hai, to bana do header ke saath
if not os.path.exists(FILE):
    with open(FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Date", "Type", "Category", "Amount", "Description"])

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        type_ = request.form.get("type")
        category = request.form.get("category")
        amount = request.form.get("amount")
        description = request.form.get("description")

        try:
            amount = float(amount)
            date = datetime.now().strftime("%Y-%m-%d")
            with open(FILE, "a", newline="") as f:
                writer = csv.writer(f)
                writer.writerow([date, type_, category, amount, description])
        except:
            pass

        return redirect(url_for("index"))

    income = 0
    expense = 0
    records = []
    with open(FILE, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            records.append(row)
            amt = float(row["Amount"])
            if row["Type"] == "Income":
                income += amt
            elif row["Type"] == "Expense":
                expense += amt

    balance = income - expense
    return render_template("index.html", income=income, expense=expense, balance=balance, records=records)

# ---- PWA related routes ----
@app.route('/manifest.json')
def manifest():
    return send_from_directory('static', 'manifest.json', mimetype='application/json')

@app.route('/service-worker.js')
def service_worker():
    return send_from_directory('static', 'service-worker.js', mimetype='application/javascript')

@app.route('/offline.html')
def offline_page():
    return send_from_directory('static', 'offline.html')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
