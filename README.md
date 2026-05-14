# Telegram Subscription Store Bot

A Telegram bot for managing a subscription/product store built with Python, aiogram 3, PostgreSQL, and SQLAlchemy.

## Tech Stack

- **Python 3.11+**
- **aiogram 3** — async Telegram Bot framework
- **PostgreSQL 15** — database
- **SQLAlchemy 2.x** — async ORM
- **Alembic** — database migrations
- **Redis 7** — FSM storage
- **pydantic-settings** — configuration management

---

## Quick Start

### 1. Clone & Setup Environment

```bash
git clone https://github.com/Abdogado889/abdo.git
cd abdo

python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

pip install -r requirements.txt
```

### 2. Configure Environment Variables

```bash
cp .env.example .env
```

Edit `.env` with your values:

```env
BOT_TOKEN=your-telegram-bot-token-here
ADMIN_IDS=[123456789]
DB_HOST=localhost
DB_PORT=5432
DB_NAME=store_bot
DB_USER=postgres
DB_PASSWORD=postgres
REDIS_HOST=localhost
REDIS_PORT=6379
```

### 3. Start PostgreSQL & Redis (Docker Compose)

```bash
docker compose up -d
```

This starts:
- **PostgreSQL** on port `5432` (with persistent volume `postgres_data`)
- **Redis** on port `6379` (with persistent volume `redis_data`)

Check that both services are healthy:

```bash
docker compose ps
```

You should see both containers with status `healthy`.

To stop the services:

```bash
docker compose down
```

To stop and **delete all data** (volumes):

```bash
docker compose down -v
```

### 4. Run Database Migrations

Generate the initial migration (first time only):

```bash
alembic revision --autogenerate -m "initial schema"
```

Apply migrations to the database:

```bash
alembic upgrade head
```

### 5. Start the Bot

```bash
python -m bot
```

The bot will start polling for updates. Open Telegram and send `/start` to your bot.

---

## Project Structure

```
├── docker-compose.yml       # PostgreSQL + Redis services
├── alembic.ini              # Alembic configuration
├── requirements.txt         # Python dependencies
├── .env.example             # Environment variables template
├── migrations/              # Alembic migrations
│   ├── env.py
│   ├── script.py.mako
│   └── versions/
└── bot/
    ├── __main__.py          # Entry point
    ├── config.py            # Settings (pydantic-settings)
    ├── loader.py            # Bot, Dispatcher, Redis storage
    ├── db/
    │   ├── base.py          # Engine & session factory
    │   ├── models/          # SQLAlchemy models
    │   │   ├── user.py
    │   │   ├── category.py
    │   │   ├── product.py
    │   │   ├── order.py
    │   │   └── payment.py
    │   └── repositories/    # Data access layer
    │       └── user_repo.py
    ├── handlers/
    │   ├── user/            # User-facing handlers
    │   │   └── start.py
    │   └── admin/           # Admin handlers (coming soon)
    ├── keyboards/           # Inline & reply keyboards
    ├── middlewares/
    │   └── db_session.py    # Auto session inject + commit/rollback
    ├── filters/             # Custom filters
    ├── states/              # FSM states
    └── utils/
        └── logging.py       # Structured logging setup
```

---

## Development

### Useful Commands

| Command | Description |
|---------|-------------|
| `docker compose up -d` | Start PostgreSQL & Redis |
| `docker compose down` | Stop services |
| `docker compose logs -f postgres` | View PostgreSQL logs |
| `docker compose logs -f redis` | View Redis logs |
| `alembic revision --autogenerate -m "msg"` | Create new migration |
| `alembic upgrade head` | Apply all migrations |
| `alembic downgrade -1` | Rollback last migration |
| `python -m bot` | Start the bot |
