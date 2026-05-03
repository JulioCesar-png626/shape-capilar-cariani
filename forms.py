from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, validators

class FormularioCadastro(FlaskForm):
    # Aqui criamos os campos exatamente como o views.py espera
    nome_completo = StringField('Nome Completo', [validators.DataRequired(), validators.Length(min=1, max=100)])
    email = StringField('E-mail', [validators.DataRequired(), validators.Email()])
    cpf = StringField('CPF', [validators.DataRequired()])
    cep = StringField('CEP', [validators.DataRequired()])
    salvar = SubmitField('Finalizar Cadastro')