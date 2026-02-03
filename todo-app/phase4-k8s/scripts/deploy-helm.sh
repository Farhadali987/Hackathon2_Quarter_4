#!/bin/bash

# Script to deploy the Todo Chatbot application using Helm

# Check if Helm is available
if ! command -v helm &> /dev/null; then
    echo "Helm is not installed. Please install Helm and try again."
    exit 1
fi

# Check if kubectl is available
if ! command -v kubectl &> /dev/null; then
    echo "kubectl is not installed. Please install kubectl and try again."
    exit 1
fi

echo "Adding required Helm repositories..."

# Add the Bitnami repository for PostgreSQL and Redis
helm repo add bitnami https://charts.bitnami.com/bitnami
helm repo update

echo "Deploying Todo Chatbot application..."

# Install the chart with the release name 'todo-app'
helm install todo-app ./helm/ -f ./helm/values.yaml

if [ $? -eq 0 ]; then
    echo "Todo Chatbot application deployed successfully!"
    echo "Checking deployment status..."
    kubectl get pods -n default
else
    echo "Failed to deploy Todo Chatbot application"
    exit 1
fi

echo "Deployment complete!"