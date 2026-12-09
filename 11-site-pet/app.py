from datetime import datetime
from flask import Flask, render_template

#CARREGAR AS FUNCIONALIDADES DO FLASK NA VARIAVEL app.
app = Flask(__name__)

#ATUALIZAR A DATA NO RODAPE DA PAGINA
@app.context_processor
def atualizar_data():
    return{ "anoAtual": datetime.now().year}

# CARREGA A PÁGINA index.html
@app.route('/')
def index():
    return render_template('index.html')
# CARREGA A PÁGINA sobre.html
@app.route('/sobre')
def sobre():
    return render_template('sobre.html')
# CARREGA A PÁGINA servirços.html
@app.route('/servicos')
def servicos():
    return render_template('servicos.html')
# CARREGA A PÁGINA servirços.html
@app.route('/produtos')
def produtos():
    return render_template('produtos.html')

if __name__ =='__main__':
    app.run(debug=True)