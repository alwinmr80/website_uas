from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/perangkat-keras")
def perangkat_keras():
    return render_template("perangkat_keras.html")

@app.route("/perangkat-lunak")
def perangkat_lunak():
    return render_template("perangkat_lunak.html")

@app.route("/database")
def database():
    return render_template("database.html")

@app.route("/jaringan")
def jaringan():
    return render_template("jaringan.html")

if __name__ == "__main__":
    app.run()