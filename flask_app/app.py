from flask import Flask
from flask import render_template
from flask import request

app = Flask(__name__)

@app.route('/')
def index():
    nama = request.args.get('nama')
    return render_template('index.html', nama=nama)

@app.route('/hasil', methods=['POST'])
def hasil():
    nama = request.form.get('nama')
    return render_template('hasil.html', nama=nama)

if __name__ == "__main__":
    app.run(debug=True)
