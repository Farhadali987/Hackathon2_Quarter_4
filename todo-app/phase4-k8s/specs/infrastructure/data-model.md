# Data Model: Phase IV Infrastructure

## Overview
This document defines the data models for the infrastructure components of Phase IV: Local Kubernetes Deployment of the Todo Chatbot.

## Docker Image Entity
- **Name**: String (e.g., "todo-backend", "todo-frontend")
- **Tag**: String (e.g., "latest", "v1.0.0")
- **BaseImage**: String (e.g., "python:3.11-slim", "node:18-alpine")
- **BuildContext**: String (path to build context)
- **Ports**: List of integers (e.g., [8000], [3000])
- **EnvironmentVariables**: Map of key-value pairs
- **DockerfileContent**: String (content of the Dockerfile)

## Kubernetes Deployment Entity
- **Name**: String (e.g., "todo-backend", "todo-frontend")
- **Namespace**: String (e.g., "todo-app")
- **Replicas**: Integer (default: 1)
- **Image**: String (e.g., "todo-backend:latest")
- **Ports**: List of objects with containerPort and protocol
- **Resources**: Object with requests and limits for CPU and memory
  - **Requests**: Object
    - **CPU**: String (e.g., "100m")
    - **Memory**: String (e.g., "128Mi")
  - **Limits**: Object
    - **CPU**: String (e.g., "500m")
    - **Memory**: String (e.g., "512Mi")
- **Environment**: List of environment variable definitions
- **ConfigMaps**: List of ConfigMap references
- **Secrets**: List of Secret references
- **Labels**: Map of key-value pairs for identification
- **Selectors**: Map of key-value pairs for pod selection

## Kubernetes Service Entity
- **Name**: String (e.g., "todo-backend-service")
- **Namespace**: String (e.g., "todo-app")
- **Type**: String (e.g., "ClusterIP", "NodePort", "LoadBalancer")
- **Selector**: Map of key-value pairs to match pods
- **Ports**: List of port objects with port, targetPort, and protocol
- **Labels**: Map of key-value pairs for identification

## Kubernetes Ingress Entity
- **Name**: String (e.g., "todo-ingress")
- **Namespace**: String (e.g., "todo-app")
- **Host**: String (e.g., "todo.local")
- **Paths**: List of path objects mapping to services
  - **Path**: String (e.g., "/", "/api")
  - **ServiceName**: String (e.g., "todo-frontend", "todo-backend")
  - **ServicePort**: String or Integer (e.g., 80, "http")
- **TLS**: Optional list of TLS configuration objects
- **Annotations**: Map of key-value pairs for ingress controller configuration

## ConfigMap Entity
- **Name**: String (e.g., "todo-config")
- **Namespace**: String (e.g., "todo-app")
- **Data**: Map of key-value pairs containing configuration data
- **Labels**: Map of key-value pairs for identification

## Secret Entity
- **Name**: String (e.g., "todo-secret")
- **Namespace**: String (e.g., "todo-app")
- **Data**: Map of key-base64EncodedValue pairs containing sensitive data
- **Type**: String (e.g., "Opaque", "kubernetes.io/tls")
- **Labels**: Map of key-value pairs for identification

## Helm Chart Entity
- **Name**: String (e.g., "todo-app")
- **Version**: String (semantic version, e.g., "0.1.0")
- **AppVersion**: String (application version, e.g., "1.0.0")
- **Description**: String (brief description of the chart)
- **Dependencies**: List of chart dependency objects
  - **Name**: String (e.g., "postgresql", "redis")
  - **Version**: String (e.g., "~10.3.16")
  - **Repository**: String (e.g., "https://charts.bitnami.com/bitnami")
  - **Condition**: String (optional condition for enabling dependency)
- **Values**: Map of configurable parameters
- **Templates**: List of Kubernetes manifest templates
- **Maintainers**: List of maintainer objects with name and email

## Namespace Entity
- **Name**: String (e.g., "todo-app")
- **Labels**: Map of key-value pairs for identification
- **Annotations**: Map of key-value pairs for additional metadata