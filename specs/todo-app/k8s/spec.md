# Todo Application Kubernetes Specification

## Overview

This document specifies the Kubernetes deployment configuration for the Todo Application. The application is deployed in phases, starting with local Minikube deployment (Phase IV) and evolving to production on DigitalOcean Kubernetes (DOKS) with Dapr integration (Phase V).

## Cluster Architecture

### Minikube (Phase IV)
- Single-node cluster for local development and testing
- Resource limitations appropriate for local development
- Local storage provisions
- Ingress for external access

### DOKS (Phase V)
- Multi-node production cluster
- Auto-scaling node pools
- Managed load balancers
- Production-grade security and monitoring

## Kubernetes Resources

### 1. Namespaces

#### Production Namespace
```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: todo-app-prod
  labels:
    name: todo-app-prod
```

#### Development Namespace
```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: todo-app-dev
  labels:
    name: todo-app-dev
```

### 2. ConfigMaps

#### Application Configuration ConfigMap
```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: todo-app-config
  namespace: todo-app-prod
data:
  DATABASE_URL: "postgresql://user:password@neon-cluster:5432/todo_db"
  JWT_SECRET: "your-jwt-secret"
  OPENAI_API_KEY: "your-openai-api-key"
  REDIS_URL: "redis://redis-service:6379"
  LOG_LEVEL: "info"
  ENVIRONMENT: "production"
```

### 3. Secrets

#### Application Secrets
```yaml
apiVersion: v1
kind: Secret
metadata:
  name: todo-app-secrets
  namespace: todo-app-prod
type: Opaque
data:
  # Base64 encoded values
  db-password: <base64-encoded-password>
  jwt-secret: <base64-encoded-jwt-secret>
  openai-api-key: <base64-encoded-api-key>
  admin-password: <base64-encoded-admin-password>
```

### 4. Deployments

#### Backend API Deployment
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: backend-api
  namespace: todo-app-prod
spec:
  replicas: 3
  selector:
    matchLabels:
      app: backend-api
  template:
    metadata:
      labels:
        app: backend-api
    spec:
      containers:
      - name: backend-api
        image: todo-backend:latest
        ports:
        - containerPort: 8000
        env:
        - name: DATABASE_URL
          valueFrom:
            secretKeyRef:
              name: todo-app-secrets
              key: db-password
        - name: JWT_SECRET
          valueFrom:
            secretKeyRef:
              name: todo-app-secrets
              key: jwt-secret
        - name: LOG_LEVEL
          valueFrom:
            configMapKeyRef:
              name: todo-app-config
              key: LOG_LEVEL
        resources:
          requests:
            memory: "256Mi"
            cpu: "250m"
          limits:
            memory: "512Mi"
            cpu: "500m"
        livenessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /ready
            port: 8000
          initialDelaySeconds: 5
          periodSeconds: 5
```

#### Frontend Deployment
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: frontend
  namespace: todo-app-prod
spec:
  replicas: 3
  selector:
    matchLabels:
      app: frontend
  template:
    metadata:
      labels:
        app: frontend
    spec:
      containers:
      - name: frontend
        image: todo-frontend:latest
        ports:
        - containerPort: 3000
        env:
        - name: API_BASE_URL
          value: "http://backend-api:8000"
        resources:
          requests:
            memory: "128Mi"
            cpu: "100m"
          limits:
            memory: "256Mi"
            cpu: "200m"
        livenessProbe:
          httpGet:
            path: /
            port: 3000
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /
            port: 3000
          initialDelaySeconds: 5
          periodSeconds: 5
```

#### AI Service Deployment (Phase III+)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: ai-service
  namespace: todo-app-prod
spec:
  replicas: 2
  selector:
    matchLabels:
      app: ai-service
  template:
    metadata:
      labels:
        app: ai-service
    spec:
      containers:
      - name: ai-service
        image: todo-ai-service:latest
        ports:
        - containerPort: 8001
        env:
        - name: OPENAI_API_KEY
          valueFrom:
            secretKeyRef:
              name: todo-app-secrets
              key: openai-api-key
        - name: BACKEND_API_URL
          value: "http://backend-api:8000"
        resources:
          requests:
            memory: "512Mi"
            cpu: "500m"
          limits:
            memory: "1Gi"
            cpu: "1"
        livenessProbe:
          httpGet:
            path: /health
            port: 8001
          initialDelaySeconds: 60
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /ready
            port: 8001
          initialDelaySeconds: 10
          periodSeconds: 5
```

### 5. Services

#### Backend API Service
```yaml
apiVersion: v1
kind: Service
metadata:
  name: backend-api
  namespace: todo-app-prod
spec:
  selector:
    app: backend-api
  ports:
    - protocol: TCP
      port: 8000
      targetPort: 8000
  type: ClusterIP
```

#### Frontend Service
```yaml
apiVersion: v1
kind: Service
metadata:
  name: frontend
  namespace: todo-app-prod
spec:
  selector:
    app: frontend
  ports:
    - protocol: TCP
      port: 3000
      targetPort: 3000
  type: ClusterIP
```

#### AI Service (Phase III+)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: ai-service
  namespace: todo-app-prod
spec:
  selector:
    app: ai-service
  ports:
    - protocol: TCP
      port: 8001
      targetPort: 8001
  type: ClusterIP
```

### 6. Ingress

#### Application Ingress
```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: todo-app-ingress
  namespace: todo-app-prod
  annotations:
    nginx.ingress.kubernetes.io/rewrite-target: /
    cert-manager.io/cluster-issuer: letsencrypt-prod
spec:
  tls:
  - hosts:
    - todoapp.example.com
    secretName: todoapp-tls
  rules:
  - host: todoapp.example.com
    http:
      paths:
      - path: /
        pathType: Prefix
        backend:
          service:
            name: frontend
            port:
              number: 3000
      - path: /api
        pathType: Prefix
        backend:
          service:
            name: backend-api
            port:
              number: 8000
      - path: /ai
        pathType: Prefix
        backend:
          service:
            name: ai-service
            port:
              number: 8001
```

### 7. Persistent Volumes (for databases, if applicable)

#### PostgreSQL Data Volume
```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: postgres-pv
spec:
  storageClassName: do-block-storage
  capacity:
    storage: 20Gi
  accessModes:
    - ReadWriteOnce
  hostPath:
    path: /data/postgres
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: postgres-pvc
  namespace: todo-app-prod
spec:
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 20Gi
  storageClassName: do-block-storage
```

### 8. Network Policies

#### Default Deny Policy
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: default-deny
  namespace: todo-app-prod
spec:
  podSelector: {}
  policyTypes:
  - Ingress
  - Egress
```

#### Application Allow Policy
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: app-allow
  namespace: todo-app-prod
spec:
  podSelector:
    matchLabels:
      app: backend-api
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          app: frontend
    - podSelector:
        matchLabels:
          app: ai-service
    ports:
    - protocol: TCP
      port: 8000
  egress:
  - to:
    - podSelector:
        matchLabels:
          app: postgres
    ports:
    - protocol: TCP
      port: 5432
```

## Dapr Integration (Phase V)

### 1. Dapr Configuration
```yaml
apiVersion: dapr.io/v1alpha1
kind: Configuration
metadata:
  name: dapr-config
  namespace: todo-app-prod
spec:
  tracing:
    samplingRate: "1"
    zipkin:
      endpointAddress: "http://zipkin.default.svc.cluster.local:9411/api/v2/spans"
  mtls:
    enabled: true
  httpPipeline:
    handlers:
    - name: validator
      type: middleware.http.validator
```

### 2. State Store Component
```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: todo-statestore
  namespace: todo-app-prod
spec:
  type: state.redis
  version: v1
  metadata:
  - name: redisHost
    value: redis-master:6379
  - name: redisPassword
    secretKeyRef:
      name: redis
      key: redis-password
auth:
  secretStore: kubernetes
```

### 3. Pub/Sub Component (for Kafka)
```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: todo-pubsub
  namespace: todo-app-prod
spec:
  type: pubsub.kafka
  version: v1
  metadata:
  - name: brokers
    value: "kafka-cluster:9092"
  - name: consumerGroup
    value: "todo-app"
  - name: authRequired
    value: "false"
```

### 4. Dapr-Annotated Deployments

#### Backend API with Dapr Sidecar
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: backend-api-dapr
  namespace: todo-app-prod
spec:
  replicas: 3
  selector:
    matchLabels:
      app: backend-api-dapr
  template:
    metadata:
      labels:
        app: backend-api-dapr
      annotations:
        dapr.io/enabled: "true"
        dapr.io/app-id: "backend-api"
        dapr.io/app-port: "8000"
        dapr.io/config: "dapr-config"
        dapr.io/enable-api-logging: "true"
    spec:
      containers:
      - name: backend-api
        image: todo-backend:latest
        ports:
        - containerPort: 8000
        env:
        - name: DAPR_HTTP_ENDPOINT
          value: "http://localhost:3500"
        resources:
          requests:
            memory: "256Mi"
            cpu: "250m"
          limits:
            memory: "512Mi"
            cpu: "500m"
```

## Kafka Integration (Phase V)

### 1. Kafka Topics
```yaml
apiVersion: kafka.strimzi.io/v1beta2
kind: KafkaTopic
metadata:
  name: todo-events
  namespace: todo-app-prod
  labels:
    strimzi.io/cluster: my-cluster
spec:
  partitions: 3
  replicas: 1
  config:
    retention.ms: 604800000
    segment.bytes: 1073741824
---
apiVersion: kafka.strimzi.io/v1beta2
kind: KafkaTopic
metadata:
  name: todo-commands
  namespace: todo-app-prod
  labels:
    strimzi.io/cluster: my-cluster
spec:
  partitions: 3
  replicas: 1
  config:
    retention.ms: 604800000
    segment.bytes: 1073741824
```

### 2. Kafka Cluster
```yaml
apiVersion: kafka.strimzi.io/v1beta2
kind: Kafka
metadata:
  name: my-cluster
  namespace: todo-app-prod
spec:
  kafka:
    version: 3.6.0
    replicas: 3
    listeners:
      - name: plain
        port: 9092
        type: internal
        tls: false
      - name: tls
        port: 9093
        type: internal
        tls: true
    config:
      offsets.topic.replication.factor: 3
      transaction.state.log.replication.factor: 3
      transaction.state.log.min.isr: 2
      default.replication.factor: 3
      min.insync.replicas: 2
      inter.broker.protocol.version: "3.6"
    storage:
      type: jbod
      volumes:
      - id: 0
        type: persistent-claim
        size: 10Gi
        deleteClaim: false
  zookeeper:
    replicas: 3
    storage:
      type: persistent-claim
      size: 5Gi
      deleteClaim: false
  entityOperator:
    topicOperator: {}
    userOperator: {}
```

## Monitoring and Observability

### 1. Resource Quotas
```yaml
apiVersion: v1
kind: ResourceQuota
metadata:
  name: todo-app-quota
  namespace: todo-app-prod
spec:
  hard:
    requests.cpu: "4"
    requests.memory: 8Gi
    limits.cpu: "8"
    limits.memory: 16Gi
    persistentvolumeclaims: "10"
    services: "10"
    secrets: "20"
    configmaps: "20"
```

### 2. Horizontal Pod Autoscaler
```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: backend-api-hpa
  namespace: todo-app-prod
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: backend-api
  minReplicas: 2
  maxReplicas: 10
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 70
  - type: Resource
    resource:
      name: memory
      target:
        type: Utilization
        averageUtilization: 80
```

### 3. Service Monitor (for Prometheus)
```yaml
apiVersion: monitoring.coreos.com/v1
kind: ServiceMonitor
metadata:
  name: backend-api-monitor
  namespace: todo-app-prod
spec:
  selector:
    matchLabels:
      app: backend-api
  endpoints:
  - port: metrics
    interval: 30s
    path: /metrics
```

## Security

### 1. Pod Security Standards
```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: todo-app-prod
  labels:
    pod-security.kubernetes.io/enforce: restricted
    pod-security.kubernetes.io/audit: restricted
    pod-security.kubernetes.io/warn: restricted
```

### 2. RBAC Configuration
```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  namespace: todo-app-prod
  name: todo-app-role
rules:
- apiGroups: [""]
  resources: ["pods", "services", "configmaps", "secrets"]
  verbs: ["get", "list", "create", "update", "patch", "delete"]
---
apiVersion: rbac.authorization.k8s.io/v1
kind: RoleBinding
metadata:
  name: todo-app-rolebinding
  namespace: todo-app-prod
subjects:
- kind: ServiceAccount
  name: default
  namespace: todo-app-prod
roleRef:
  kind: Role
  name: todo-app-role
  apiGroup: rbac.authorization.k8s.io
```

## Deployment Strategy

### 1. Rolling Update Strategy
- Default rolling update strategy with max surge of 25% and max unavailable of 25%
- Zero-downtime deployments using readiness probes
- Health checks to ensure service availability during updates

### 2. Canary Deployments (Production)
```yaml
apiVersion: argoproj.io/v1alpha1
kind: Rollout
metadata:
  name: backend-api-rollout
  namespace: todo-app-prod
spec:
  replicas: 5
  strategy:
    canary:
      steps:
      - setWeight: 20
      - pause: {duration: 2m}
      - setWeight: 40
      - pause: {duration: 2m}
      - setWeight: 60
      - pause: {duration: 2m}
      - setWeight: 80
      - pause: {duration: 2m}
  selector:
    matchLabels:
      app: backend-api
  template:
    metadata:
      labels:
        app: backend-api
    spec:
      containers:
      - name: backend-api
        image: todo-backend:new-version
```

## Helm Chart Structure

### 1. Chart.yaml
```yaml
apiVersion: v2
name: todo-app
description: Todo Application Helm Chart
type: application
version: 1.0.0
appVersion: "1.0.0"
dependencies:
  - name: postgresql
    version: "12.1.6"
    repository: "https://charts.bitnami.com/bitnami"
    condition: postgresql.enabled
  - name: redis
    version: "17.3.11"
    repository: "https://charts.bitnami.com/bitnami"
    condition: redis.enabled
```

### 2. Values.yaml
```yaml
# Default values for todo-app
replicaCount: 3

image:
  repository: todo-backend
  pullPolicy: IfNotPresent
  tag: "latest"

service:
  type: ClusterIP
  port: 8000

ingress:
  enabled: true
  className: "nginx"
  annotations:
    cert-manager.io/cluster-issuer: letsencrypt-prod
  hosts:
    - host: todoapp.example.com
      paths:
        - path: /
          pathType: Prefix

resources:
  requests:
    memory: 256Mi
    cpu: 250m
  limits:
    memory: 512Mi
    cpu: 500m

nodeSelector: {}

tolerations: []

affinity: {}

# Additional configurations for Phase IV-V
dapr:
  enabled: false
  appId: backend-api

kafka:
  enabled: false
  brokerUrl: "kafka-cluster:9092"
```

## DOKS-Specific Configuration

### 1. Load Balancer Configuration
```yaml
apiVersion: v1
kind: Service
metadata:
  name: todo-app-lb
  namespace: todo-app-prod
  annotations:
    service.beta.kubernetes.io/do-loadbalancer-name: "todo-app-lb"
    service.beta.kubernetes.io/do-loadbalancer-protocol: "https"
    service.beta.kubernetes.io/do-loadbalancer-certificate-id: "your-cert-id"
spec:
  type: LoadBalancer
  ports:
    - name: http
      port: 80
      targetPort: 3000
    - name: https
      port: 443
      targetPort: 3000
  selector:
    app: frontend
```

### 2. DigitalOcean Block Storage Class
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: do-block-storage
provisioner: dobs.csi.digitalocean.com
volumeBindingMode: WaitForFirstConsumer
parameters:
  fsType: ext4
```

This Kubernetes specification provides a complete deployment configuration for the Todo Application, starting with Minikube for local development and scaling to DOKS for production with Dapr integration. The configuration includes all necessary Kubernetes resources, Dapr integration for Phase V, Kafka for event streaming, and proper security configurations.