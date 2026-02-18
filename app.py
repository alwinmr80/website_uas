from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/hardware')
def hardware():
    return render_template('hardware.html')

@app.route('/software')
def software():
    return render_template('software.html')

@app.route('/database')
def database():
    return render_template('database.html')

@app.route('/jaringan')
def jaringan():
    return render_template('jaringan.html')

if __name__ == '__main__':
    app.run(debug=True)