FROM node:24
RUN mkdir /opt/express && cd /opt/express && npm install express@5.3.0 && mv node_modules /node_modules
