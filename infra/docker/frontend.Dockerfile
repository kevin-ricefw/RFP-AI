FROM node:20-alpine

WORKDIR /app/apps/frontend

COPY apps/frontend/package*.json ./
RUN npm install
COPY apps/frontend ./

CMD ["npm", "run", "dev", "--", "-H", "0.0.0.0", "-p", "3000"]
