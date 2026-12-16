
from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/parceiro')
def parceiro():
    return render_template('parceiro.html')

@app.route('/servicos')
def servicos():
    return render_template('serviços.html')

@app.route('/sobre')
def sobre():
    return render_template('sobre.html')

if __name__ == '__main__':
    app.run(debug=True)