from flask import Flask, render_template, request
from prompts import answer_question, summarize_text, generate_story

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    response = ""

    if request.method == "POST":
        action = request.form["action"]
        user_input = request.form["user_input"]

        if action == "question":
            response = answer_question(user_input)
        elif action == "summary":
            response = summarize_text(user_input)
        elif action == "story":
            response = generate_story(user_input)

    return render_template("index.html", response=response)

@app.route("/feedback", methods=["POST"])
def feedback():
    fb = request.form["feedback"]
    with open("feedback.txt", "a") as f:
        f.write(fb + "\n")
    return "Thank you for your feedback!"

if __name__ == "__main__":
    app.run(debug=True)