FROM node:18-alpine

WORKDIR /app

# Paket listesini kopyala
COPY package*.json ./

# Bağımlılıkları kur
RUN npm install

# Tüm dosyaları kopyala
COPY . .

# React'in dış dünyaya açıldığı port
EXPOSE 3000

CMD ["npm", "start"]