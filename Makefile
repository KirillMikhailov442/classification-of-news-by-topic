.PHONY: build up down logs ml test backend frontend clean

# Собрать образы backend и frontend
build:
	docker compose build

# Запустить сайт: http://localhost:8080 (API: http://localhost:8000)
up:
	docker compose up

# Остановить контейнеры
down:
	docker compose down

# Логи работающих контейнеров
logs:
	docker compose logs -f

# Обучить модель (перезаписывает model/news_classifier.pkl)
ml:
	docker compose run --rm ml

# Запустить тесты
test:
	docker compose run --rm test

# Запустить только бэкенд
backend:
	docker compose up backend

# Запустить только фронтенд
frontend:
	docker compose up frontend

# Удалить остановленные контейнеры и образы
clean:
	docker compose down --rmi all
