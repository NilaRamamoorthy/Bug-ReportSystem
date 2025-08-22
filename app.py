from flask import Flask, render_template, request, redirect, url_for, jsonify

app = Flask(__name__)

# In-memory storage for bug reports
bugs = []
bug_id_counter = 1

@app.route("/report", methods=["GET"])
def report_form():
    return render_template("report.html")

@app.route("/submit-report", methods=["POST"])
def submit_report():
    global bug_id_counter
    title = request.form.get("title")
    description = request.form.get("description")
    priority = request.form.get("priority")

    if not title or not description or not priority:
        return "All fields are required", 400

    bug = {
        "id": bug_id_counter,
        "title": title,
        "description": description,
        "priority": priority
    }
    bugs.append(bug)
    bug_id_counter += 1

    return redirect(url_for("report_confirm"))

@app.route("/report-confirm")
def report_confirm():
    return render_template("confirm.html")

@app.route("/bugs")
def list_bugs():
    priority = request.args.get("priority")
    if priority:
        filtered = [b for b in bugs if b["priority"].lower() == priority.lower()]
    else:
        filtered = bugs
    return jsonify(filtered)

@app.route("/bug/<int:id>")
def bug_details(id):
    bug = next((b for b in bugs if b["id"] == id), None)
    if not bug:
        return f"No bug found with ID {id}", 404
    return render_template("bug_details.html", bug=bug)

if __name__ == "__main__":
    app.run(debug=False)
