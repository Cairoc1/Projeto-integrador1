# app.py
from flask import Flask, render_template, request, redirect, url_for
from models import db, Transacao
from datetime import datetime

app = Flask(__name__)

# Configuração do banco de dados SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Inicializa o SQLAlchemy com a aplicação
db.init_app(app)

# Cria as tabelas no banco (se não existirem)
with app.app_context():
    db.create_all()

# ==================== ROTAS ====================

@app.route('/')
def index():
    """
    Página inicial:
    - Lista todas as transações
    - Calcula saldo total, total de receitas e despesas
    """
    transacoes = Transacao.query.order_by(Transacao.data.desc()).all()

    # Cálculo dos totais
    total_receitas = sum(t.valor for t in transacoes if t.tipo == 'receita')
    total_despesas = sum(t.valor for t in transacoes if t.tipo == 'despesa')
    saldo = total_receitas - total_despesas

    return render_template('index.html',
                           transacoes=transacoes,
                           saldo=saldo,
                           total_receitas=total_receitas,
                           total_despesas=total_despesas)

@app.route('/criar', methods=['GET', 'POST'])
def criar():
    """
    Cria uma nova transação:
    - GET: exibe o formulário
    - POST: recebe os dados, valida e salva no banco
    """
    if request.method == 'POST':
        descricao = request.form['descricao']
        valor = float(request.form['valor'])
        tipo = request.form['tipo']
        categoria = request.form['categoria']
        data_str = request.form['data']

        # Converte a string da data para objeto date
        data = datetime.strptime(data_str, '%Y-%m-%d').date()

        nova_transacao = Transacao(
            descricao=descricao,
            valor=valor,
            tipo=tipo,
            categoria=categoria,
            data=data
        )

        db.session.add(nova_transacao)
        db.session.commit()

        return redirect(url_for('index'))

    # Se for GET, apenas renderiza o formulário
    return render_template('criar.html')

@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    """
    Edita uma transação existente:
    - GET: exibe formulário preenchido com os dados atuais
    - POST: atualiza os dados no banco
    """
    transacao = Transacao.query.get_or_404(id)

    if request.method == 'POST':
        transacao.descricao = request.form['descricao']
        transacao.valor = float(request.form['valor'])
        transacao.tipo = request.form['tipo']
        transacao.categoria = request.form['categoria']
        transacao.data = datetime.strptime(request.form['data'], '%Y-%m-%d').date()

        db.session.commit()
        return redirect(url_for('index'))

    # Para o GET, envia a transação para o template
    return render_template('editar.html', transacao=transacao)

@app.route('/excluir/<int:id>')
def excluir(id):
    """
    Remove uma transação (operação simples, sem confirmação)
    """
    transacao = Transacao.query.get_or_404(id)
    db.session.delete(transacao)
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/visualizar/<int:id>')
def visualizar(id):
    """
    Exibe os detalhes de uma transação (opcional)
    """
    transacao = Transacao.query.get_or_404(id)
    return render_template('visualizar.html', transacao=transacao)

if __name__ == '__main__':
    app.run(debug=True)