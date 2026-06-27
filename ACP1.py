from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        name = request.form["name"]
        goal = int(request.form["goal"])
        consumed = int(request.form["consumed"])

        percentage = (consumed / goal) * 100

        if percentage >= 100:
            message = "Congratulations! You reached your daily water goal."
        else:
            remaining = goal - consumed
            message = f"You need {remaining} more glasses to reach your goal."

        result = {
            "name": name,
            "goal": goal,
            "consumed": consumed,
            "percentage": round(percentage, 2),
            "message": message
        }

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)