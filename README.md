# API Flask - Sistema de Gerenciamento de Usuários

Este repositório contém uma API RESTful estruturada em Python utilizando o microframework Flask para o gerenciamento simplificado de usuários. O projeto adota uma arquitetura com separação clara de responsabilidades entre a camada de transporte e a camada de negócio ), contando com uma suíte abrangente de testes automatizados e esteira de integração contínua (CI/CD).

## Tecnologias e Ferramentas

- Python 3.11+
- Flask - Microframework para a construção dos endpoints HTTP e renderização da interface.
- Pytest - Framework de testes automatizados.
- Selenium - Automação de testes End-to-End em interface real.
- Black - Formatador estrito de código fonte.
- Flake8 - Analisador estático para conformidade com a PEP 8.
- GitHub Actions - Esteira automatizada de Integração Contínua.

## Estrutura de Diretórios

```text
PROJETO-FLASK/
│
├── .github/workflows/
│   └── ci.yml # Configuração da esteira automatizada no GitHub
│
├── app/
│   ├── routes/
│   │   └── user_routes.py # Controladores HTTP 
│   │
│   ├── services/
│   │   └── user_service.py # Regras de negócio e persistência volátil
│   │
│   ├── templates/
│   │   └── users.html # Interface Web assíncrona 
│   │
│   └── __init__.py # Inicialização do App e registro de Blueprints
│
├── tests/
│   ├── unit/        # Testes de unidade isolados da camada de serviço
│   ├── integration/ # Testes de integração entre rotas e serviços
│   ├── functional/  # Testes funcionais de caixa-preta dos fluxos da API
│   └── e2e/         # Testes fim-a-fim de interface com Selenium
│
├── .flake8          # Parâmetros de análise do linter
├── pyproject.toml   # Diretrizes de formatação do Black
├── requirements.txt # Dependências resolvidas do projeto
└── run.py           # Ponto de entrada do servidor local
```
## Instalação e Execução Local

### Ambiente
Navegue até a pasta raiz do projeto e ative o ambiente virtual:

python -m venv venv
\venv\Scripts\Activate
pip install -r requirements.txt

### Validar Qualidade Local 
Garanta a formatação e a conformidade estática do código executando:

black .
flake8 .

### Executar Testes de Backend
Testes executados diretamente em memória 

pytest --ignore=tests/e2e/

### Inicializar o Servidor da API

python run.py
A interface gráfica disponível em: http://localhost:5000

### Testes Ena-To-End
Com o servidor Flask ativo em segundo plano em um terminal separado, execute os testes do Selenium:

pytest tests/e2e/

---