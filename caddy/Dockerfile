FROM node:24.24.0 AS builder
WORKDIR /app
COPY frontend/package.json frontend/package-lock.json frontend/.npmrc ./
RUN npm ci
COPY frontend/ ./
RUN npm run build

FROM caddy:2.11.4 
COPY caddy/Caddyfile /etc/caddy/Caddyfile
COPY --from=builder /app/dist/ /srv/