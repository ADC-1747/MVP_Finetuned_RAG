FROM node:20-slim

WORKDIR /app

# Install dependencies
COPY package*.json ./
RUN npm install

# Install nodemon for hot reload
RUN npm install -g nodemon

# Copy source
COPY ./src ./src

# Run Express with hot reload
CMD ["nodemon", "src/index.js"]
