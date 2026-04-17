FROM node:22-bullseye-slim

WORKDIR /app

# Enable pnpm
RUN corepack enable && corepack prepare pnpm@latest --activate

# We don't copy package.json right away or run install here if we want to rely on volume
# But it's good practice for the base image to have it.
COPY package.json pnpm-lock.yaml ./
RUN pnpm install

COPY . .

EXPOSE 3000

CMD ["pnpm", "run", "dev --webpack"]
