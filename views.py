from flask import render_template, request, redirect, url_for, session, flash
from app import app, db
from models import Clientes
from forms import FormularioCadastro

# --- ROTA 1: PÁGINA INICIAL ---
@app.route('/')
def inicio():
    return render_template('inicio.html', titulo='Shape Capilar - Renato Cariani')
# 1. APÓS O CADASTRO -> VAI PARA DETALHES
@app.route('/cadastro', methods=['GET', 'POST'])
def cadastro():
    form = FormularioCadastro()
    if form.validate_on_submit():
        # ... (seu código de salvar no banco de dados) ...
        return redirect(url_for('detalhes')) # Mude para detalhes
    return render_template('cadastro.html', form=form)

# 2. ROTA DETALHES (Já temos o detalhes.html)
@app.route('/detalhes')
def detalhes():
    return render_template('detalhes.html')

# 3. NOVA ROTA PARA O PROFESSOR
@app.route('/teste')
def teste():
    return render_template('teste.html')

# 4. ROTA DO PAGAMENTO (QR CODE)
@app.route('/pagamento')
def pagamento():
    return render_template('qrcode.html')

# 5. ROTA DE SUCESSO
@app.route('/sucesso')
def sucesso():
    return render_template('sucesso.html')