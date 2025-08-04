# Etapa 1: Build de la app
FROM node:18-alpine AS builder

WORKDIR /app

COPY package.json package-lock.json ./
COPY . .

RUN npm install --legacy-peer-deps
RUN npm run build

# Etapa 2: Imagen final para producción
FROM node:18-alpine

WORKDIR /app

COPY --from=builder /app ./

ENV NODE_ENV production
EXPOSE 3000

CMD ["npm", "start"]
