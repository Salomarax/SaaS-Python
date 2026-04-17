# Usamos Alpine en lugar de Bullseye (mucho más ligero)
FROM node:22-alpine

WORKDIR /app

# Alpine no trae bash por defecto, a veces webpack o scripts lo necesitan.
# libc6-compat es necesario para algunos binarios de node en Alpine.
RUN apk add --no-cache libc6-compat

# Habilitamos pnpm
RUN corepack enable && corepack prepare pnpm@latest --activate

# Copiamos solo los archivos de dependencias primero para aprovechar la caché de Docker
COPY package.json pnpm-lock.yaml ./

# Instalamos y limpiamos la caché de pnpm en el mismo paso para no dejar capas pesadas
RUN pnpm install --frozen-lockfile && \
    pnpm store prune

# Copiamos el resto del código (Asegúrate de tener el .dockerignore!)
COPY . .

EXPOSE 3000

CMD ["pnpm", "run", "dev", "--webpack"]
