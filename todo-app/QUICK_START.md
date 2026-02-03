# Todo App - Quick Start Guide

## 🚀 Getting Started with Phase 5 (Recommended)

### Prerequisites Checklist
- [ ] Python 3.11+ installed
- [ ] Docker and Docker Compose installed
- [ ] kubectl CLI installed (for Kubernetes deployment)
- [ ] Git installed
- [ ] PostgreSQL client (optional, for direct DB access)

### Option 1: Local Development (Fastest)

```bash
# 1. Navigate to Phase 5
cd phase5-cloud-native

# 2. Run setup script
chmod +x scripts/setup.sh
./scripts/setup.sh

# 3. Start the backend
cd backend
source venv/bin/activate  # On Windows: venv\Scripts\activate
uvicorn src.main:app --reload

# 4. Access the API
# API: http://localhost:8000
# Docs: http://localhost:8000/docs
```

### Option 2: Docker Compose (Recommended for Testing)

```bash
# 1. Navigate to Phase 5
cd phase5-cloud-native

# 2. Start all services
docker-compose up -d

# 3. Check status
docker-compose ps

# 4. View logs
docker-compose logs -f backend

# 5. Access the API
# API: http://localhost:8000
# Docs: http://localhost:8000/docs
```

### Option 3: Kubernetes (Production)

```bash
# 1. Navigate to Phase 5
cd phase5-cloud-native

# 2. Deploy to Kubernetes
chmod +x scripts/deploy.sh
./scripts/deploy.sh

# 3. Check deployment
kubectl get pods -n todo-app
kubectl get services -n todo-app

# 4. Access via port-forward (if no ingress)
kubectl port-forward -n todo-app svc/todo-backend 8000:8000

# 5. Access the API
# API: http://localhost:8000
# Docs: http://localhost:8000/docs
```

## 📋 API Quick Reference

### Authentication
```bash
# All endpoints require JWT token in Authorization header
# Format: Authorization: Bearer <token>
```

### Tasks
```bash
# Create task
POST /api/v1/tasks
{
  "title": "Complete project",
  "description": "Finish Phase 5 implementation",
  "priority": "high",
  "due_date": "2026-01-15T23:59:59",
  "is_recurring": false,
  "tags": "work,urgent"
}

# Get all tasks
GET /api/v1/tasks

# Search tasks
GET /api/v1/tasks/search?query=project&priority=high&sort_by=due_date

# Get overdue tasks
GET /api/v1/tasks/overdue

# Complete task
POST /api/v1/tasks/{id}/complete

# Update task
PUT /api/v1/tasks/{id}

# Delete task
DELETE /api/v1/tasks/{id}
```

### Reminders
```bash
# Create reminder
POST /api/v1/reminders
{
  "task_id": "task-uuid",
  "reminder_type": "email",
  "reminder_time": "2026-01-15T09:00:00",
  "message": "Don't forget!",
  "is_recurring": false
}

# Get upcoming reminders
GET /api/v1/reminders/upcoming?hours=24

# Cancel reminder
POST /api/v1/reminders/{id}/cancel
```

### Tags
```bash
# Create tag
POST /api/v1/tags
{
  "name": "urgent",
  "color": "#EF4444",
  "description": "High priority items"
}

# Get popular tags
GET /api/v1/tags/popular

# Add tag to task
POST /api/v1/tags/tasks/{task_id}/tags/{tag_id}

# Get task tags
GET /api/v1/tags/tasks/{task_id}/tags
```

## 🔧 Configuration

### Environment Variables (.env)
```bash
# Database
DATABASE_URL=postgresql://postgres:changeme@localhost:5432/todo_db

# Authentication
SECRET_KEY=your-secret-key-here
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Dapr
DAPR_HTTP_ENDPOINT=http://localhost:3500

# Kafka
KAFKA_BROKERS=localhost:9092

# Redis
REDIS_HOST=localhost
REDIS_PORT=6379
```

## 🐛 Troubleshooting

### Issue: Database connection failed
```bash
# Check PostgreSQL is running
docker-compose ps postgres

# Check connection
psql -h localhost -U postgres -d todo_db

# Restart database
docker-compose restart postgres
```

### Issue: Port already in use
```bash
# Find process using port 8000
lsof -i :8000  # On Linux/Mac
netstat -ano | findstr :8000  # On Windows

# Kill the process or use different port
uvicorn src.main:app --port 8001
```

### Issue: Kubernetes pods not starting
```bash
# Check pod status
kubectl get pods -n todo-app

# View pod logs
kubectl logs -n todo-app <pod-name>

# Describe pod for events
kubectl describe pod -n todo-app <pod-name>

# Check resources
kubectl top pods -n todo-app
```

## 📊 Monitoring

### Access Prometheus
```bash
# Port forward
kubectl port-forward -n todo-app svc/prometheus 9090:9090

# Access at: http://localhost:9090
```

### Access Grafana
```bash
# Port forward
kubectl port-forward -n todo-app svc/grafana 3000:3000

# Access at: http://localhost:3000
# Default credentials: admin/admin
```

## 🧪 Testing

### Run Tests
```bash
cd backend
pytest

# With coverage
pytest --cov=src --cov-report=html

# View coverage report
open htmlcov/index.html
```

### Manual API Testing
```bash
# Using curl
curl -X GET http://localhost:8000/health

# Using httpie
http GET http://localhost:8000/health

# Using Postman
# Import OpenAPI spec from http://localhost:8000/openapi.json
```

## 📚 Additional Resources

- **API Documentation**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI Spec**: http://localhost:8000/openapi.json
- **Health Check**: http://localhost:8000/health
- **Readiness Check**: http://localhost:8000/ready

## 🎯 Next Steps

1. **Explore the API**: Visit http://localhost:8000/docs
2. **Create your first task**: Use the POST /api/v1/tasks endpoint
3. **Set up reminders**: Create reminders for your tasks
4. **Organize with tags**: Create and apply tags to tasks
5. **Try advanced search**: Use filters and sorting
6. **Monitor the system**: Check Prometheus and Grafana
7. **Deploy to production**: Use the Kubernetes deployment script

## 💡 Tips

- Use the interactive API docs at `/docs` for easy testing
- Check the health endpoint regularly to ensure services are running
- Use tags for better organization
- Set up recurring tasks for repetitive work
- Enable reminders to never miss deadlines
- Monitor Prometheus metrics for performance insights

## 🆘 Getting Help

- Check the comprehensive README in each phase directory
- Review the implementation summary
- Check API documentation at `/docs`
- Look at example requests in the API docs
- Review logs: `docker-compose logs -f` or `kubectl logs -f`

---

**Happy Task Managing! 🎉**
