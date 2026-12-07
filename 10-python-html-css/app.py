# INSTALAR UM PROGRAMA.
# pip install flask

from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

# O ENDEREÇO MUDOU PARA 127.0.0.1:5000/SOBRE
@app.route('/sobre')
def sobre():
    return render_template('sobre.html')

@app.route('/servico')
def servico():
    return render_template('servico.html')

# FUNÇÃO PARA EXECUTAR O ARQUIVO PYTHON (APP.PY).
if __name__ == '__main__':
    app.run(debug=True)