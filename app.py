from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "Auto-scaled VM is running!"

app.run(host="0.0.0.0", port=80)
