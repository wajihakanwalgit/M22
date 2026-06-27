from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/calculate_bill", methods=["POST"])
def calculate_bill():
    units = int(request.form["units"])
    billamount = units * 10

    if units <= 100:
        message = "below 100 "
    elif units <= 200:
        message = "below 200 "
    else:
        message = "above 200 "

    return render_template("index.html", units=units, billamount=billamount, message=message)

if __name__ == "__main__":
    app.run(debug=True)
