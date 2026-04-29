from flask import Flask, render_template
import random

app = Flask(__name__)

@app.route('/')
def home():
    temperature = round(random.uniform(20, 35), 2)
    humidity = round(random.uniform(40, 80), 2)
    return render_template("index.html",
                           temperature=temperature,
                           humidity=humidity)

app.run(debug=True)