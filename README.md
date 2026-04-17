# Req Saas - Technical Specifications

Saas for regulatory requirements management.

## Quick Start

Follow these steps after downloading the repository to get the development environment running:

1. **Install required software** (see Software Requirements below)
2. **Clone the repository** (if not already done)
3. **Navigate to the project directory**:
   ```bash
   cd req_saas
   ```
4. **Start the development stack**:
   ```bash
   just up
   ```
5. **Wait for containers to start** (first run builds images, may take several minutes)
6. **Run database migrations**:
   ```bash
   just manage migrate
   ```
7. **Create a superuser account** (optional, for admin access):
   ```bash
   just manage createsuperuser
   ```
8. **Access the application**:
   - Backend: http://localhost:8000
   - Frontend: http://localhost:3000

9. **View logs** (if needed):
   ```bash
   just logs
   ```

10. **Stop the stack** when done:
    ```bash
    just down
    ```

## Software Requirements

### Required for Docker-based Development (Recommended)
- **Docker**: Latest stable version (20.10+)
- **Docker Compose**: v2.0+ (included with Docker Desktop)
- **just**: Latest stable version (task runner)
  - Install: `cargo install just` or via package manager
  - Alternative: Use `docker compose` commands directly instead of `just`

### Required for Local Development (Without Docker)
- **Python**: 3.13.* (exact version required)
- **uv**: Latest stable version (Python package manager)
  - Install: `curl -LsSf https://astral.sh/uv/install.sh | sh`
- **Node.js**: 18+ or 20+ (LTS recommended)
- **pnpm**: 8+ or 9+ (frontend package manager)
  - Install: `npm install -g pnpm`

### Optional Development Tools
- **Git**: For version control
- **Pre-commit**: For git hooks (installed via uv)
- **IDE/Editor**: VS Code, PyCharm, or similar with Python/TypeScript support

### Verification Commands
```bash
# Check Docker
docker --version
docker compose version

# Check just
just --version

# Check Python (local dev only)
python --version

# Check uv (local dev only)
uv --version

# Check Node.js (local dev only)
node --version

# Check pnpm (local dev only)
pnpm --version
```

## Tech Stack

### Backend
- **Python**: 3.13.* (exact version required)
- **Django**: 6.0.3
- **Django REST Framework**: 3.17.1
- **PostgreSQL**: via psycopg 3.3.3
- **Redis**: 7.4.0
- **Gunicorn**: 25.3.0 (production WSGI server)
- **Package Manager**: uv (with lockfile `uv.lock`)

### Frontend
- **Framework**: Next.js (TypeScript)
- **Package Manager**: pnpm (workspace configured)
- **Build Tool**: Webpack (dev), production build via Next.js

### Development Tools
- **Linting**: Ruff 0.15.8
- **Type Checking**: mypy 1.19.1 with Django/DRF stubs
- **Testing**: pytest 9.0.2, pytest-django 4.12.0
- **Coverage**: coverage 7.13.5 with django-coverage-plugin
- **Pre-commit**: pre-commit 4.5.1
- **Task Runner**: just (justfile)

## Environment Setup

### Prerequisites
- Docker and Docker Compose
- Python 3.13
- uv (Python package manager)
- Node.js (for frontend development)
- pnpm (for frontend)

### Local Development

#### Environment Variables
Local environment files are located in `.envs/.local/`:

- `.django` - Django configuration
- `.postgres` - PostgreSQL configuration

**Note**: Production environment files in `.envs/.production/` are gitignored so they must be created manually with production secrets.

#### Docker Compose Configuration
- **Local**: `docker-compose.local.yml`
- **Production**: `docker-compose.production.yml`

Local services:
- `django` - Django application (port 8000)
- `postgres` - PostgreSQL database
- `frontend` - Next.js frontend (port 3000)

Production services:
- `django` - Django application
- `postgres` - PostgreSQL database
- `redis` - Redis cache
- `traefik` - Reverse proxy with SSL (ports 80, 443)
- `nginx` - Static file server

## Justfile Commands

The project uses `just` as a task runner. Available commands:

```bash
just                    # List all available commands
just build [args]       # Build python image
just up                 # Start up containers
just down               # Stop containers
just frontup            # Start up frontend
just frontdown          # Stop frontend
just prune [args]       # Remove containers and their volumes
just logs [args]        # View container logs (follow mode)
just manage <args>      # Execute manage.py command in django container
just run <args>         # Run command in specific service container
```

### Common Workflows

**Start full stack:**
```bash
just up
```

**Start only backend:**
```bash
just up
just frontdown
```

**Run Django migrations:**
```bash
just manage migrate
```

**Create superuser:**
```bash
just manage createsuperuser
```

**Run tests:**
```bash
just run django pytest
```

**View logs:**
```bash
just logs django
just logs frontend
```

## Docker Architecture

### Local Development Dockerfiles
- `compose/local/django/Dockerfile` - Django with development dependencies
- `compose/local/frontend/Dockerfile` - Next.js with hot reload
- `compose/production/postgres/Dockerfile` - PostgreSQL (shared with production)

### Production Dockerfiles
- `compose/production/django/Dockerfile` - Optimized Django image
- `compose/production/postgres/Dockerfile` - PostgreSQL
- `compose/production/nginx/Dockerfile` - Nginx for static files
- `compose/production/traefik/Dockerfile` - Traefik reverse proxy

### Volumes
Local:
- `req_saas_local_postgres_data` - PostgreSQL data
- `req_saas_local_postgres_data_backups` - Database backups

Production:
- `production_postgres_data` - PostgreSQL data
- `production_postgres_data_backups` - Database backups
- `production_traefik` - Traefik ACME certificates
- `production_django_media` - Django media files

## Development Workflow

### Backend Development

**With Docker:**
```bash
just up
# Changes are mounted via volume, hot reload enabled
```

**Type checking:**
```bash
just run django mypy req_saas
```

**Running tests:**
```bash
just run django pytest
just coverage
# generates HTML report in htmlcov/ directory
```

**Linting:**
```bash
just run django ruff check req_saas
just run django ruff format req_saas
```

### Frontend Development

**With Docker:**
```bash
just frontup
# Changes are mounted via volume, hot reload enabled
```

### Code Quality

**Pre-commit hooks:**
```bash
pre-commit install
pre-commit run --all-files
```

**Ruff configuration:**
- Comprehensive rule set (100+ rules enabled)
- Ignores: RUF012, S101, SIM102
- Single-line imports enforced
- Excludes: migrations, staticfiles

**MyPy configuration:**
- Python 3.13 target
- Django and DRF stubs enabled
- Migrations ignored
- Settings module: `config.settings.test`

## Project Structure

```
.
├── compose/              # Docker configurations
│   ├── local/           # Development Dockerfiles
│   └── production/      # Production Dockerfiles
├── config/              # Django settings and configuration
│   └── settings/        # Environment-specific settings
├── frontend/            # Next.js frontend
│   ├── app/            # Next.js app directory
│   ├── components/     # React components
│   └── lib/            # Utility libraries
├── req_saas/           # Main Django application
├── .envs/              # Environment variables
│   ├── .local/        # Local development (tracked)
│   └── .production/   # Production (gitignored)
├── justfile           # Task runner commands
├── pyproject.toml     # Python dependencies and tool config
└── uv.lock           # Locked Python dependencies
```

## Dependency Management

### Python Dependencies
- **Production**: Defined in `pyproject.toml` [project.dependencies]
- **Development**: Defined in `pyproject.toml` [dependency-groups.dev]
- **Lockfile**: `uv.lock` (do not edit manually)
- **Installation**: `uv sync` (installs all dependencies)

### Frontend Dependencies
- **Configuration**: `frontend/package.json`
- **Lockfile**: `frontend/pnpm-lock.yaml`
- **Workspace**: `frontend/pnpm-workspace.yaml`
- **Installation**: `pnpm install` (in frontend directory)

## Testing Configuration

**Pytest settings** (pyproject.toml):
- Settings module: `config.settings.test`
- Reuses database between tests
- Import mode: importlib
- Test files: `tests.py`, `test_*.py`

**Coverage settings**:
- Include: `req_saas/**`
- Omit: `*/migrations/*`, `*/tests/*`
- Plugin: django_coverage_plugin

## Production Deployment

1. **Set environment variables** in `.envs/.production/`:
   - `.django` - Django secrets, ALLOWED_HOSTS, etc.
   - `.postgres` - Database credentials

2. **Build and start production stack**:
   ```bash
   export COMPOSE_FILE="docker-compose.production.yml"
   just build
   just up
   ```

3. **Traefik** handles SSL automatically via Let's Encrypt on ports 80/443

4. **Nginx** serves static media files from the mounted volume

## Key Technical Details

### Python Version
- **Exact requirement**: `==3.13.*`
- Do not use other Python versions - dependencies are pinned to 3.13

### Database
- **Local**: PostgreSQL container with debug credentials
- **Production**: PostgreSQL with production credentials (configure in `.envs/.production/.postgres`)

### Redis
- Used in production for caching (not in local development)
- Version: 7.2

### Static Files
- **Local**: Served by Django dev server
- **Production**: Served by Nginx from mounted volume

### Media Files
- **Local**: Stored locally
- **Production**: Stored in `production_django_media` volume, served by Nginx

### CORS
- Configured via `django-cors-headers==4.9.0`
- Settings in Django configuration

### Authentication
- `django-allauth[mfa]==65.15.0` for authentication
- Password hashing with `argon2-cffi==25.1.0`

### Error Tracking
- `sentry-sdk==2.56.0` integrated
- Configure DSN in production environment

## Troubleshooting

### Container startup issues
```bash
just logs django
just logs postgres
```

### Database connection issues
- Verify PostgreSQL container is running
- Check `.envs/.local/.postgres` credentials
- Ensure network connectivity between containers

### Frontend build issues
```bash
just frontdown
just build frontend
just frontup
```

### Dependency issues
```bash
# Python
uv sync --reinstall

# Frontend
cd frontend
pnpm install --force
```

### Volume cleanup
```bash
just prune  # Removes all containers and volumes
```
