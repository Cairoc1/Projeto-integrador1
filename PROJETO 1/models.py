# models.py
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Transacao(db.Model):
    """
    Modelo que representa uma transação financeira (receita ou despesa).
    Mapeia a tabela 'transacao' no banco de dados.
    """
    __tablename__ = 'transacao'

    id = db.Column(db.Integer, primary_key=True)
    descricao = db.Column(db.String(100), nullable=False)
    valor = db.Column(db.Float, nullable=False)
    tipo = db.Column(db.String(10), nullable=False)  # 'receita' ou 'despesa'
    categoria = db.Column(db.String(50), nullable=False)
    data = db.Column(db.Date, nullable=False, default=datetime.today)

    def __repr__(self):
        return f'<Transacao {self.descricao} R${self.valor}>'