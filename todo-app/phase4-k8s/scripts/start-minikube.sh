#!/bin/bash

# Script to start Minikube with appropriate settings for the Todo Chatbot application

echo "Starting Minikube with Docker driver..."

# Start Minikube with sufficient resources for the application
minikube start --driver=docker --memory=4096 --cpus=2

if [ $? -eq 0 ]; then
    echo "Minikube started successfully!"
    echo "Current status:"
    minikube status
else
    echo "Failed to start Minikube"
    exit 1
fi

# Enable ingress addon for routing
echo "Enabling ingress addon..."
minikube addons enable ingress

if [ $? -eq 0 ]; then
    echo "Ingress addon enabled successfully!"
else
    echo "Failed to enable ingress addon"
    exit 1
fi

echo "Minikube setup complete!"