# ATIVIDADE_AVALIATIVA — Cenário A: Locadora de Veículos

Atividade Aula 11 — MVC completo em Flask (vale 1,0 ponto).

## Como rodar

```bash
cd ATIVIDADE_AVALIATIVA
pip install -r requirements.txt
python app.py
```

Depois acesse **http://127.0.0.1:5000/** no navegador.

Na primeira execução o `app.py` cria o arquivo `locadora.db` (SQLite) e
já semeia 2 clientes e 3 veículos de exemplo, só para facilitar o teste
da tela de nova locação sem precisar cadastrar tudo manualmente.

## Estrutura (padrão MVC)

```
ATIVIDADE_AVALIATIVA/
├── app.py                     # cria o Flask, registra o Blueprint, cria o banco
├── extensions.py              # instância única do SQLAlchemy (db)
├── requirements.txt
├── models/
│   ├── __init__.py            # importa todos os models
│   ├── modelo_base.py         # ModeloBase: id, criado_em, salvar(), excluir()
│   ├── cliente_locadora.py    # ClienteLocadora
│   ├── veiculo.py             # Veiculo
│   └── locacao.py             # Locacao (2 FKs: cliente_id, veiculo_id)
├── controllers/
│   ├── __init__.py            # importa o Blueprint
│   └── locadora_controller.py # Blueprint "locadora" com todas as rotas
└── views/
    └── templates/
        ├── layout.html               # template base + menu
        └── locadora/
            ├── listar.html           # lista de locações
            ├── form.html             # formulário de nova locação
            ├── clientes.html         # lista + cadastro de clientes
            └── veiculos.html         # lista + cadastro de veículos
```

## Tabelas e relacionamentos

- **ClienteLocadora** (1) ──< **Locacao** (N) via `cliente_id`
- **Veiculo** (1) ──< **Locacao** (N) via `veiculo_id`

`Locacao` tem as **2 chaves estrangeiras** exigidas pelo critério de
avaliação, e os `relationship()`/`back_populates` estão configurados
nos três models.

## Rotas principais

| Método | Rota | Ação |
|--------|------|------|
| GET | `/` | redireciona para `/locadora/` |
| GET | `/locadora/` | lista as locações |
| GET/POST | `/locadora/nova` | formulário e cadastro de nova locação |
| POST | `/locadora/<id>/encerrar` | encerra uma locação e libera o veículo |
| GET | `/locadora/clientes` | lista + cadastra clientes |
| GET | `/locadora/veiculos` | lista + cadastra veículos |

## Checklist dos critérios da atividade

- [x] `ModeloBase` + 3 tabelas com FK corretas (ClienteLocadora, Veiculo, Locacao)
- [x] Controller: listar + cadastrar funcionando (locações, clientes e veículos)
- [x] View: uso de `for`, `if` e `url_for` no Jinja (ver `listar.html` e `form.html`)
- [x] Projeto roda sem erro + Blueprint registrado em `app.py`
