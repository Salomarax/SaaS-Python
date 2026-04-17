export COMPOSE_FILE := "docker-compose.local.yml"

## Just does not yet manage signals for subprocesses reliably, which can lead to unexpected behavior.
## Exercise caution before expanding its usage in production environments.
## For more information, see https://github.com/casey/just/issues/2473 .


# Default command to list all available commands.
default:
    @just --list

# build: Build python image.
build *args:
    @echo "Building python image..."
    @docker compose build {{args}}

# up: Start up containers.
up:
    @echo "Starting up containers..."
    @docker compose up -d --remove-orphans

# down: Stop containers.
down:
    @echo "Stopping containers..."
    @docker compose down

# frontup: Start up frontend.
frontup:
    @echo "Starting frontend..."
    @docker compose up -d frontend

# frontdown: Stop frontend.
frontdown:
    @echo "Stopping frontend..."
    @docker compose stop frontend
    @docker compose rm -f frontend

# prune: Remove containers and their volumes.
prune *args:
    @echo "Killing containers and removing volumes..."
    @docker compose down -v {{args}}

# logs: View container logs
logs *args:
    @docker compose logs -f {{args}}

# coverage: Run tests, generate HTML coverage report, and copy to host
coverage:
    @docker rm -f django_coverage > /dev/null 2>&1 || true
    @mkdir -p htmlcov
    @docker compose run --name django_coverage django sh -c "\
        coverage run -m pytest && \
        coverage html && \
        chown -R $(id -u):$(id -g) /app/htmlcov"
    @docker cp django_coverage:/app/htmlcov/. ./htmlcov/
    @docker rm -f django_coverage

# manage: Executes `manage.py` command.
manage +args:
    @docker compose run --rm django python ./manage.py {{args}}

# run: Run a command inside a specific service container
run +args:
    @docker compose run --rm {{args}}
