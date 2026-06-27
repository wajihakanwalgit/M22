from flask import Flask, render_template, request

app = Flask(__name__)

def count_vowels(text):
    vowels = "aeiouAEIOU"
    return sum(1 for char in text if char in vowels)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    input_text = ""

    if request.method == "POST":
        input_text = request.form["text"]
        result = count_vowels(input_text)

    return render_template("index.html", result=result, text=input_text)

if __name__ == "__main__":
    app.run(debug=True)