#!/bin/bash

# Script to set up port forwarding for the Todo Chatbot application

echo "Setting up port forwarding for Todo Chatbot application..."

# Forward frontend service to local port 3000
echo "Forwarding frontend service to localhost:3000..."
kubectl port-forward svc/todo-frontend 3000:3000 &

FRONTEND_PID=$!

# Forward backend service to local port 8000
echo "Forwarding backend service to localhost:8000..."
kubectl port-forward svc/todo-backend 8000:8000 &

BACKEND_PID=$!

echo "Port forwarding established:"
echo "Frontend: http://localhost:3000"
echo "Backend: http://localhost:8000"

echo "Press Ctrl+C to stop port forwarding..."
trap "kill $FRONTEND_PID $BACKEND_PID; exit" INT

# Wait for processes to finish
wait $FRONTEND_PID $BACKEND_PID