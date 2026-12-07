#INSTALAR UM PROGRAMA
#PIP INSTALL FLASK

from flask import Flask, render_template
#CRIAR UMA VARIAVEL (APP) COM AS FUNCIONALIDADES DO FLASK

app = Flask(__name__)

#FUNÇAO PARA CHAMAR O ARQUIVO PRINCIPAL(INDEX.HTML)
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/Sobre')
def home():
    return render_template('sobre.html')
# FUNÇAO PARA EXECULTAR O ARQUIVO PYTHON(APP.PY)
if __name__ == '__main__':
    app.run(debug=True)