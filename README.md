# Lab 1 — Flask REST API (lab1maliy)

## Опис
Базовий REST API на Flask. Має ендпоінти `/` (вітання користувача) і `/healthcheck` (статус сервісу).

## Запуск локально
```bash
python -m venv env
source env/bin/activate
pip install -r requirements.txt
flask --app app run -h 0.0.0.0 -p 8080
```

## Запуск у Docker
```bash
docker-compose build
docker-compose up
```

