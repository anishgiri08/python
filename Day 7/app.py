# Use flask function
from flask import Flask, render_template, request

app = Flask(__name__)

# File (What to open)
@app.route("/")

def home():
    return render_template("index.html")

@app.route("/submit",methods=["POST"])

def submit():
    name = request.form.get("username")
    return "Welcome " + name
    

app.run(debug=True)