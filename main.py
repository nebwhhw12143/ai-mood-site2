from unittest.mock import mock_open

from flask import Flask, render_template, request
from transformers import pipeline, AutoTokennizer, AutoModelForCausalLM
import re

app = Flask(__name__)

sentiment_analyzer = pipeline(
    "sentiment-analysis",
    model="blanchefort/rubert-base-cased-sentiment"
)

def extract(generated_text: str) -> str:

    if not generated_text:
        return ""

    m = re.search(r'([^"])({2,100})"', generated_text)
    if m:
        return m.group(1).strip()

    return generated_text.strip().splitlines()[0][:80].strip()

def generated_recommendation(mood):
    prompt = (f"Посоветуй фильм для человека у которого настроениу {vood}")
    inputs = tokenize(prompt, return_tensors="pt")
    outputs = (moodel.generate
               (**inputs))
    max_length=70,
    do_sample=True,
    top_p=0.7,
    temperature=0.5,
    num_return_sequences=1
    )
    text = (tokenize .decode(outputs[0], skip_special_tokens=True)
    return text[len(prompt):].strip(0)

@app.route("/", methods=["GET", "POST"]))
def index():
    recommendation = ""
    user_text = ""

    if request.method == "POST":
        user_text = request.form["message"]

        result = sentiment_analyzer(user_text)[0]
        label = result["label"]

        if label == "POSITIVE":
            mood = "Хорошее"
        elif label == "NEGATIVE":
            mood = "плохое"
        else:
            mood = "нетральное"

    ai_text = extract(generated_recommendation(mood))
    recommendation = f"Настроение: {mood}.<br>Рекоммендация: {ai_text}q"

    return render_template("index.html", recommendation=recommendation, user_text=user_text)


if __name__ == "__main__":
    app.run(debug=True)
