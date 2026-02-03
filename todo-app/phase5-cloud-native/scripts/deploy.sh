#!/bin/bash

# Phase V Deployment Script for Kubernetes
# This script deploys the complete Phase V application to Kubernetes

set -e

echo "=========================================="
echo "Phase V Todo App - Kubernetes Deployment"
echo "=========================================="

# Configuration
NAMESPACE="todo-app"
KUBECTL="kubectl"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Functions
print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

print_info() {
    echo -e "${YELLOW}ℹ $1${NC}"
}

# Check if kubectl is installed
if ! command -v kubectl &> /dev/null; then
    print_error "kubectl is not installed. Please install kubectl first."
    exit 1
fi

print_success "kubectl is installed"

# Check if cluster is accessible
if ! kubectl cluster-info &> /dev/null; then
    print_error "Cannot connect to Kubernetes cluster. Please check your kubeconfig."
    exit 1
fi

print_success "Connected to Kubernetes cluster"

# Create namespace
print_info "Creating namespace: $NAMESPACE"
$KUBECTL apply -f doks/namespace.yaml
print_success "Namespace created"

# Deploy secrets
print_info "Deploying secrets..."
$KUBECTL apply -f doks/secrets/
print_success "Secrets deployed"

# Deploy configmaps
print_info "Deploying configmaps..."
$KUBECTL apply -f doks/configmaps/
print_success "Configmaps deployed"

# Deploy infrastructure (PostgreSQL, Redis, Kafka)
print_info "Deploying infrastructure services..."
$KUBECTL apply -f doks/deployments/postgres-deployment.yaml
$KUBECTL apply -f doks/deployments/redis-deployment.yaml
$KUBECTL apply -f doks/deployments/kafka-deployment.yaml
print_success "Infrastructure services deployed"

# Wait for infrastructure to be ready
print_info "Waiting for infrastructure services to be ready..."
$KUBECTL wait --for=condition=ready pod -l app=postgres -n $NAMESPACE --timeout=300s
$KUBECTL wait --for=condition=ready pod -l app=redis -n $NAMESPACE --timeout=300s
$KUBECTL wait --for=condition=ready pod -l app=kafka -n $NAMESPACE --timeout=300s
print_success "Infrastructure services are ready"

# Deploy Dapr components
print_info "Deploying Dapr components..."
$KUBECTL apply -f doks/dapr/
print_success "Dapr components deployed"

# Deploy backend application
print_info "Deploying backend application..."
$KUBECTL apply -f doks/deployments/backend-deployment.yaml
print_success "Backend application deployed"

# Deploy services
print_info "Deploying services..."
$KUBECTL apply -f doks/services/
print_success "Services deployed"

# Deploy ingress
print_info "Deploying ingress..."
$KUBECTL apply -f doks/ingress.yaml
print_success "Ingress deployed"

# Deploy monitoring (optional)
read -p "Do you want to deploy monitoring (Prometheus/Grafana)? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    print_info "Deploying monitoring stack..."
    $KUBECTL apply -f doks/monitoring/
    print_success "Monitoring stack deployed"
fi

# Wait for backend to be ready
print_info "Waiting for backend application to be ready..."
$KUBECTL wait --for=condition=ready pod -l app=todo-backend -n $NAMESPACE --timeout=300s
print_success "Backend application is ready"

# Display deployment status
echo ""
echo "=========================================="
echo "Deployment Status"
echo "=========================================="
$KUBECTL get pods -n $NAMESPACE
echo ""
$KUBECTL get services -n $NAMESPACE
echo ""
$KUBECTL get ingress -n $NAMESPACE

# Display access information
echo ""
echo "=========================================="
echo "Access Information"
echo "=========================================="
print_info "API Documentation: https://api.todo-app.example.com/docs"
print_info "Health Check: https://api.todo-app.example.com/health"
print_info "Prometheus: http://prometheus-service:9090 (port-forward required)"
print_info "Grafana: http://grafana-service:3000 (port-forward required)"

echo ""
print_success "Deployment completed successfully!"
echo ""
print_info "To access Prometheus: kubectl port-forward -n $NAMESPACE svc/prometheus 9090:9090"
print_info "To access Grafana: kubectl port-forward -n $NAMESPACE svc/grafana 3000:3000"
print_info "To view logs: kubectl logs -f deployment/todo-backend -n $NAMESPACE"
