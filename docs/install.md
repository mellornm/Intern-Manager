# Instalação e Execução

O **Intern Manager Pro** funciona atualmente como uma **aplicação web** executada via servidor local ou em rede interna com Python e `uv`, acessível pelo navegador em qualquer computador, tablet ou celular da rede.

---

## Pré-requisitos

* **Python 3.13+**
* **[uv](https://docs.astral.sh/uv/)** (gerenciador de pacotes e ambientes Python)
* **Git**

---

## Como Executar o Projeto

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/mellornm/Intern-Manager.git
   cd Intern-Manager
   ```

2. **Instale as dependências:**
   ```bash
   uv sync
   ```

3. **Aplique as migrações do banco de dados (primeira execução ou após atualizações):**
   ```bash
   uv run alembic upgrade head
   ```

4. **Inicie o servidor web:**
   ```bash
   uv run python src/main.py
   ```

5. **Acesse no navegador:**
   * Por padrão, o servidor sobe em `http://localhost:8096` (configurável via variáveis `APP_HOST` e `APP_PORT` no arquivo `.env`).

---

## Variáveis de Ambiente (`.env`)

Você pode personalizar a execução criando um arquivo `.env` na raiz do projeto:

```env
APP_HOST=0.0.0.0
APP_PORT=8096
APP_STORAGE_SECRET=sua-chave-secreta
APP_RELOAD=false
```

---

## Dados, Backups e Atualizações

O banco de dados SQLite (`data/interns.db`), as fotos de visitas (`data/photos/`), os anexos (`data/attachments/`) e o arquivo de configurações (`data/settings.json`) ficam armazenados na pasta `data/` do projeto.

**Para atualizar o sistema com segurança:**

1. Na página **Configurações** (`/settings`), faça um **Backup do Banco de Dados** antes de atualizar (ou exporte a base em Excel na página **Estagiários**).
2. Baixe as atualizações do repositório:
   ```bash
   git pull
   uv sync
   uv run alembic upgrade head
   ```
3. Reinicie o servidor (`uv run python src/main.py`).
