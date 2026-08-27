# Cenário: A - Locadora
# Aluno: Seu Nome

"""
Instância única do SQLAlchemy, compartilhada entre app.py e os models.
Isso evita import circular (app.py importa models, models importa db).
"""

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()
