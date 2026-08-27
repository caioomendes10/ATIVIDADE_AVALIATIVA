# Cenário: A - Locadora
# Aluno: Seu Nome

"""
Ponto de entrada da aplicação.

Rodar com:
    pip install -r requirements.txt
    python app.py

Depois acesse: http://127.0.0.1:5000/
"""

from flask import Flask, redirect, url_for

from extensions import db
from controllers import locadora_bp


def create_app():
    app = Flask(
        __name__,
        template_folder="views/templates",
        static_folder="views/static"
    )
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///locadora.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SECRET_KEY"] = "chave-secreta-atividade-aula-11"  # necessária para usar flash()

    db.init_app(app)

    # Registro do Blueprint (rotas ficam disponíveis em /locadora/...)
    app.register_blueprint(locadora_bp)

    @app.route("/")
    def index():
        return redirect(url_for("locadora.listar_locacoes"))

    with app.app_context():
        # Importa os models aqui dentro para o SQLAlchemy conhecer as tabelas
        from models import ClienteLocadora, Veiculo, Locacao  # noqa: F401
        db.create_all()
        seed_dados_iniciais()

    return app


def seed_dados_iniciais():
    """Cria alguns registros de exemplo na primeira vez que o app roda,
    só para facilitar o teste (não é obrigatório, mas ajuda a validar
    a tela de listagem sem precisar cadastrar tudo manualmente)."""
    from models import ClienteLocadora, Veiculo

    if ClienteLocadora.query.count() == 0:
        db.session.add_all([
            ClienteLocadora(nome="Maria Souza", cpf="111.222.333-44", telefone="(31) 99999-0001", email="maria@email.com"),
            ClienteLocadora(nome="João Pereira", cpf="222.333.444-55", telefone="(31) 99999-0002", email="joao@email.com"),
        ])

    if Veiculo.query.count() == 0:
        db.session.add_all([
            Veiculo(placa="ABC1D23", modelo="Onix", marca="Chevrolet", ano=2022, valor_diaria=120.0),
            Veiculo(placa="XYZ9E87", modelo="HB20", marca="Hyundai", ano=2023, valor_diaria=110.0),
            Veiculo(placa="QWE4R56", modelo="Corolla", marca="Toyota", ano=2021, valor_diaria=180.0),
        ])

    db.session.commit()


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
