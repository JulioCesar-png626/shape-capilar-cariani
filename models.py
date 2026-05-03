
from app import db

class Clientes(db.Model):
    # O ID é automático, o resto o usuário preenche
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nome_completo = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    cpf = db.Column(db.String(20), nullable=False)
    cep = db.Column(db.String(10), nullable=False)

    def __repr__(self):
        return '<Name %r>' % self.nome_completo

    def __repr__(self):
        return '<Name %r>' % self.nome