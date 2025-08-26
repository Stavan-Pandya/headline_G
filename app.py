from flask import Flask, request
from src.model import generate_headline

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    headline = ""
    if request.method == "POST":
        text = request.form["article"]
        headline = generate_headline(text)
    return f"""
    <h1>Headline Generator</h1>
    <form method="POST">
        <textarea name="article" rows="6" cols="60" placeholder="Paste your news article here..."></textarea><br><br>
        <button type="submit">Generate Headline</button>
    </form>
    <h2>{headline}</h2>
    """

if __name__ == "__main__":
    app.run(debug=True)

