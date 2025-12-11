FROM node:22-alpine

WORKDIR /app

# Install dependencies first (uses package.json only so build is fast on changes to source)
COPY package*.json ./
RUN npm ci

# Copy rest of the app
COPY . .

EXPOSE 5173

# Start Vite dev server, bind to 0.0.0.0 so it's reachable from host
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0"]
