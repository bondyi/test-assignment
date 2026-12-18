# Start

**Create local .env**:
```bash
cp .env.example .env
```

**Run local:**
```bash
docker compose up
```

**Apply all migrations:**
```bash
docker compose exec server uv run manage.py migrate
```

Web page on: http://localhost:8000/