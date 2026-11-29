# Pinterest Falso

Clone simplificado do Pinterest feito com **Flask**. Os usuários criam uma conta, fazem login, publicam fotos, veem o feed e personalizam o próprio perfil.

## Funcionalidades

- Criação de conta e login
- Feed com as fotos publicadas
- Upload de fotos
- Exclusão de fotos
- Página de perfil com estilos personalizados
- Navbar compartilhada entre as páginas

## Tecnologias

- Python 3
- Flask
- Flask-SQLAlchemy (banco de dados) <!-- confirmar -->
- Flask-Login (autenticação) <!-- confirmar -->
- Flask-WTF (formulários) <!-- confirmar -->
- Flask-Bcrypt (criptografia de senhas) <!-- confirmar -->
- HTML, CSS e Jinja2

## Estrutura do projeto

```
pinterest-falso/
├── static/              # CSS, imagens e fotos enviadas
├── templates/
│   ├── homepage.html    # Página inicial
│   ├── criarconta.html  # Cadastro de usuário
│   ├── feed.html        # Feed de fotos
│   ├── perfil.html      # Perfil do usuário
│   └── navbar.html      # Barra de navegação
├── __init__.py          # Criação e configuração do app
├── forms.py             # Formulários
├── models.py            # Modelos do banco de dados
├── routes.py            # Rotas da aplicação
├── teste.py             # Testes
├── requirements.txt     # Dependências
└── README.md
```

## Como rodar o projeto

1. Clone o repositório:
   ```bash
   git clone https://github.com/SEU_USUARIO/NOME_DO_REPOSITORIO.git
   cd NOME_DO_REPOSITORIO
   ```

2. Crie e ative o ambiente virtual:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate      # Windows
   source .venv/bin/activate   # Linux/macOS
   ```

3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

4. Configure as variáveis de ambiente (crie um arquivo `.env` na raiz): <!-- confirmar -->
   ```
   SECRET_KEY=sua_chave_secreta
   DATABASE_URL=sqlite:///comunidade.db
   ```

5. Inicie a aplicação: <!-- confirmar o comando -->
   ```bash
   flask run
   ```

6. Acesse no navegador: `http://127.0.0.1:5000`

## Como usar

1. Crie uma conta na página de cadastro.
2. Faça login.
3. Publique fotos pelo seu perfil.
4. Navegue pelo feed para ver as fotos de outros usuários.
5. Exclua suas fotos quando quiser.



## Autor

Willian  
[GitHub](https://github.com/SEU_USUARIO)
