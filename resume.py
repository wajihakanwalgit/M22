from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def resume():
    data = None

    if request.method == "POST":
        data = {
            "name": request.form["name"],
            "email": request.form["email"],
            "phone": request.form["phone"],
            "education": request.form["education"],
            "skills": request.form["skills"],
            "experience": request.form["experience"]
        }

    return render_template("resume.html", data=data)

if __name__ == "__main__":
    app.run(debug=True)