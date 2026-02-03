# Phase V: Cloud Infrastructure Deployment

**Feature Branch**: `003-phase5-advanced-features`
**Created**: 2026-01-11
**Status**: Infrastructure Specification

## Overview

This specification defines the cloud infrastructure requirements, Kubernetes deployment architecture, and production deployment strategy for Phase V. The system is designed to run on managed Kubernetes services with DigitalOcean Kubernetes (DOKS) as the preferred platform.

## Cloud Platform Selection

### Primary Platform: DigitalOcean Kubernetes (DOKS)

**Rationale**:
- Cost-effective for small to medium workloads
- Simple pricing model (no hidden costs)
- Excellent documentation and developer experience
- Managed control plane (free)
- Integrated with DigitalOcean services (Load Balancer, Block Storage, Spaces)
- Good performance for the price point
- Strong community support

**Alternative Platforms**:
- **Google Kubernetes Engine (GKE)**: Better for large-scale deployments, more features
- **Azure Kubernetes Service (AKS)**: Good for Microsoft ecosystem integration
- **Amazon EKS**: Most mature, but more complex and expensive

### Infrastructure Requirements

#### Minimum Production Cluster

**Node Configuration**:
- **Node Count**: 3 nodes (for high availability)
- **Node Type**: Basic Droplets (2 vCPU, 4 GB RAM)
- **Total Resources**: 6 vCPU, 12 GB RAM
- **Storage**: 50 GB SSD per node (150 GB total)
- **Network**: 4 TB transfer per node

**Estimated Monthly Cost**: $72 ($24/node × 3 nodes)

#### Recommended Production Cluster

**Node Configuration**:
- **Node Count**: 5 nodes (better resource distribution)
- **Node Type**: General Purpose Droplets (4 vCPU, 8 GB RAM)
- **Total Resources**: 20 vCPU, 40 GB RAM
- **Storage**: 100 GB SSD per node (500 GB total)
- **Network**: 5 TB transfer per node

**Estimated Monthly Cost**: $240 ($48/node × 5 nodes)

#### Auto-Scaling Configuration

```yaml
# Cluster Autoscaler Configuration
apiVersion: v1
kind: ConfigMap
metadata:
  name: cluster-autoscaler-config
  namespace: kube-system
data:
  min-nodes: "3"
  max-nodes: "10"
  scale-down-delay: "10m"
  scale-down-unneeded-time: "10m"
```

## Kubernetes Architecture

### Namespace Organization

```
todo-app-prod/
├── default                    # Application services
├── dapr-system               # Dapr runtime components
├── redis                     # Redis state store
├── postgres                  # PostgreSQL databases
├── redpanda                  # Redpanda/Kafka (if self-hosted)
├── observability             # Prometheus, Grafana, Jaeger
├── ingress-nginx             # Ingress controller
└── cert-manager              # TLS certificate management
```

### Resource Allocation

#### Application Services

**Command Service**:
```yaml
resources:
  requests:
    cpu: 200m
    memory: 256Mi
  limits:
    cpu: 500m
    memory: 512Mi
replicas: 3
```

**Query Service**:
```yaml
resources:
  requests:
    cpu: 300m
    memory: 512Mi
  limits:
    cpu: 1000m
    memory: 1Gi
replicas: 5  # Read-heavy workload
```

**AI Service**:
```yaml
resources:
  requests:
    cpu: 500m
    memory: 1Gi
  limits:
    cpu: 2000m
    memory: 2Gi
replicas: 2
```

**Reminder Service**:
```yaml
resources:
  requests:
    cpu: 100m
    memory: 128Mi
  limits:
    cpu: 300m
    memory: 256Mi
replicas: 1  # Single instance with leader election
```

**Frontend Service**:
```yaml
resources:
  requests:
    cpu: 100m
    memory: 128Mi
  limits:
    cpu: 300m
    memory: 256Mi
replicas: 3
```

#### Infrastructure Services

**Redis**:
```yaml
resources:
  requests:
    cpu: 200m
    memory: 512Mi
  limits:
    cpu: 500m
    memory: 1Gi
replicas: 3  # Redis Sentinel for HA
```

**PostgreSQL**:
```yaml
resources:
  requests:
    cpu: 500m
    memory: 2Gi
  limits:
    cpu: 2000m
    memory: 4Gi
replicas: 3  # Primary + 2 replicas
```

**Dapr Sidecars** (per application pod):
```yaml
resources:
  requests:
    cpu: 50m
    memory: 64Mi
  limits:
    cpu: 200m
    memory: 128Mi
```

### Total Resource Requirements

**Minimum Cluster** (3 nodes × 2 vCPU, 4 GB RAM):
- **Available**: 6 vCPU, 12 GB RAM
- **System Reserved**: ~1.5 vCPU, ~3 GB RAM
- **Usable**: ~4.5 vCPU, ~9 GB RAM
- **Application Allocation**: ~3 vCPU, ~6 GB RAM
- **Buffer**: ~1.5 vCPU, ~3 GB RAM (33% buffer)

**Recommended Cluster** (5 nodes × 4 vCPU, 8 GB RAM):
- **Available**: 20 vCPU, 40 GB RAM
- **System Reserved**: ~3 vCPU, ~6 GB RAM
- **Usable**: ~17 vCPU, ~34 GB RAM
- **Application Allocation**: ~10 vCPU, ~20 GB RAM
- **Buffer**: ~7 vCPU, ~14 GB RAM (40% buffer)

## Deployment Architecture

### High-Level Deployment Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                    DIGITALOCEAN CLOUD                            │
│                                                                  │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │                  LOAD BALANCER                              │ │
│  │            (DigitalOcean Load Balancer)                     │ │
│  │              TLS Termination (Let's Encrypt)                │ │
│  └────────────────────────────────────────────────────────────┘ │
│                              │                                   │
│                              ▼                                   │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │              KUBERNETES CLUSTER (DOKS)                      │ │
│  │                                                              │ │
│  │  ┌──────────────────────────────────────────────────────┐  │ │
│  │  │           INGRESS CONTROLLER (NGINX)                  │  │ │
│  │  │         Routes: /api/*, /ws/*, /static/*              │  │ │
│  │  └──────────────────────────────────────────────────────┘  │ │
│  │                              │                               │ │
│  │         ┌────────────────────┼────────────────────┐         │ │
│  │         ▼                    ▼                    ▼          │ │
│  │  ┌─────────────┐      ┌─────────────┐      ┌─────────────┐ │ │
│  │  │  Frontend   │      │   Command   │      │    Query    │ │ │
│  │  │   Service   │      │   Service   │      │   Service   │ │ │
│  │  │  (3 pods)   │      │  (3 pods)   │      │  (5 pods)   │ │ │
│  │  └─────────────┘      └─────────────┘      └─────────────┘ │ │
│  │         │                    │                    │          │ │
│  │         │              ┌─────┴─────┐              │          │ │
│  │         │              ▼           ▼              │          │ │
│  │         │      ┌─────────────┐ ┌─────────────┐   │          │ │
│  │         │      │     AI      │ │  Reminder   │   │          │ │
│  │         │      │   Service   │ │   Service   │   │          │ │
│  │         │      │  (2 pods)   │ │  (1 pod)    │   │          │ │
│  │         │      └─────────────┘ └─────────────┘   │          │ │
│  │         │              │           │              │          │ │
│  │         └──────────────┴───────────┴──────────────┘          │ │
│  │                              │                               │ │
│  │                              ▼                               │ │
│  │  ┌──────────────────────────────────────────────────────┐  │ │
│  │  │              DAPR RUNTIME (Sidecars)                  │  │ │
│  │  │    Pub/Sub | State Store | Secrets | Service Invoke  │  │ │
│  │  └──────────────────────────────────────────────────────┘  │ │
│  │                              │                               │ │
│  │         ┌────────────────────┼────────────────────┐         │ │
│  │         ▼                    ▼                    ▼          │ │
│  │  ┌─────────────┐      ┌─────────────┐      ┌─────────────┐ │ │
│  │  │   Redis     │      │ PostgreSQL  │      │  Redpanda   │ │ │
│  │  │ (Sentinel)  │      │  (Primary   │      │   Cloud     │ │ │
│  │  │  3 pods     │      │ + Replicas) │      │  (External) │ │ │
│  │  └─────────────┘      └─────────────┘      └─────────────┘ │ │
│  │                                                              │ │
│  │  ┌──────────────────────────────────────────────────────┐  │ │
│  │  │           OBSERVABILITY STACK                         │  │ │
│  │  │  Prometheus | Grafana | Jaeger | Loki                 │  │ │
│  │  └──────────────────────────────────────────────────────┘  │ │
│  │                                                              │ │
│  └──────────────────────────────────────────────────────────┘ │
│                                                                  │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │              DIGITALOCEAN MANAGED SERVICES                  │ │
│  │                                                              │ │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │ │
│  │  │   Spaces     │  │  Managed DB  │  │   Volumes    │     │ │
│  │  │  (Backups)   │  │  (Optional)  │  │  (Storage)   │     │ │
│  │  └──────────────┘  └──────────────┘  └──────────────┘     │ │
│  └──────────────────────────────────────────────────────────┘ │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘

External Services:
┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐
│ Redpanda Cloud  │  │  Neon Postgres  │  │   OpenAI API    │
│  (Event Broker) │  │   (Database)    │  │  (AI Service)   │
└─────────────────┘  └─────────────────┘  └─────────────────┘
```

## Storage Configuration

### Persistent Volumes

**PostgreSQL Data**:
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: postgres-data
spec:
  accessModes:
    - ReadWriteOnce
  storageClassName: do-block-storage
  resources:
    requests:
      storage: 50Gi
```

**Redis Data**:
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: redis-data
spec:
  accessModes:
    - ReadWriteOnce
  storageClassName: do-block-storage
  resources:
    requests:
      storage: 10Gi
```

**Prometheus Metrics**:
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: prometheus-data
spec:
  accessModes:
    - ReadWriteOnce
  storageClassName: do-block-storage
  resources:
    requests:
      storage: 20Gi
```

### Backup Strategy

**DigitalOcean Spaces (S3-compatible)**:
```yaml
# Backup Configuration
backup:
  enabled: true
  schedule: "0 2 * * *"  # Daily at 2 AM UTC
  retention: 30  # Keep 30 days of backups
  destination: "s3://todo-app-backups"

  databases:
    - postgres
    - redis

  volumes:
    - prometheus-data
```

**Backup Script**:
```bash
#!/bin/bash
# backup-databases.sh

# PostgreSQL backup
kubectl exec -n postgres postgres-0 -- \
  pg_dump -U todo_app todo_db | \
  gzip > /tmp/postgres-backup-$(date +%Y%m%d).sql.gz

# Upload to Spaces
s3cmd put /tmp/postgres-backup-*.sql.gz \
  s3://todo-app-backups/postgres/

# Redis backup
kubectl exec -n redis redis-0 -- \
  redis-cli --rdb /tmp/dump.rdb

kubectl cp redis/redis-0:/tmp/dump.rdb \
  /tmp/redis-backup-$(date +%Y%m%d).rdb

s3cmd put /tmp/redis-backup-*.rdb \
  s3://todo-app-backups/redis/
```

## Networking

### Ingress Configuration

**File**: `k8s/ingress/ingress.yaml`

```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: todo-app-ingress
  namespace: default
  annotations:
    cert-manager.io/cluster-issuer: "letsencrypt-prod"
    nginx.ingress.kubernetes.io/ssl-redirect: "true"
    nginx.ingress.kubernetes.io/rate-limit: "100"
    nginx.ingress.kubernetes.io/proxy-body-size: "10m"
spec:
  ingressClassName: nginx
  tls:
  - hosts:
    - api.todo-app.com
    - app.todo-app.com
    secretName: todo-app-tls
  rules:
  - host: api.todo-app.com
    http:
      paths:
      - path: /api/v1
        pathType: Prefix
        backend:
          service:
            name: api-gateway
            port:
              number: 80
  - host: app.todo-app.com
    http:
      paths:
      - path: /
        pathType: Prefix
        backend:
          service:
            name: frontend-service
            port:
              number: 80
```

### Load Balancer

**DigitalOcean Load Balancer** (automatically provisioned):
```yaml
apiVersion: v1
kind: Service
metadata:
  name: ingress-nginx-controller
  namespace: ingress-nginx
  annotations:
    service.beta.kubernetes.io/do-loadbalancer-name: "todo-app-lb"
    service.beta.kubernetes.io/do-loadbalancer-protocol: "http"
    service.beta.kubernetes.io/do-loadbalancer-algorithm: "round_robin"
    service.beta.kubernetes.io/do-loadbalancer-healthcheck-path: "/healthz"
    service.beta.kubernetes.io/do-loadbalancer-healthcheck-protocol: "http"
spec:
  type: LoadBalancer
  ports:
  - name: http
    port: 80
    targetPort: 80
  - name: https
    port: 443
    targetPort: 443
  selector:
    app: ingress-nginx
```

**Estimated Cost**: $12/month

### DNS Configuration

**DigitalOcean DNS** (or external DNS provider):

```
# A Records
api.todo-app.com    → Load Balancer IP
app.todo-app.com    → Load Balancer IP

# CNAME Records
www.todo-app.com    → app.todo-app.com
```

## TLS/SSL Certificates

### Cert-Manager Configuration

**File**: `k8s/cert-manager/cluster-issuer.yaml`

```yaml
apiVersion: cert-manager.io/v1
kind: ClusterIssuer
metadata:
  name: letsencrypt-prod
spec:
  acme:
    server: https://acme-v02.api.letsencrypt.org/directory
    email: admin@todo-app.com
    privateKeySecretRef:
      name: letsencrypt-prod
    solvers:
    - http01:
        ingress:
          class: nginx
```

**Certificate Request**:
```yaml
apiVersion: cert-manager.io/v1
kind: Certificate
metadata:
  name: todo-app-tls
  namespace: default
spec:
  secretName: todo-app-tls
  issuerRef:
    name: letsencrypt-prod
    kind: ClusterIssuer
  dnsNames:
  - api.todo-app.com
  - app.todo-app.com
```

## Monitoring and Observability

### Prometheus Configuration

**File**: `k8s/monitoring/prometheus-config.yaml`

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: prometheus-config
  namespace: observability
data:
  prometheus.yml: |
    global:
      scrape_interval: 15s
      evaluation_interval: 15s

    scrape_configs:
    - job_name: 'kubernetes-pods'
      kubernetes_sd_configs:
      - role: pod
      relabel_configs:
      - source_labels: [__meta_kubernetes_pod_annotation_prometheus_io_scrape]
        action: keep
        regex: true
      - source_labels: [__meta_kubernetes_pod_annotation_prometheus_io_path]
        action: replace
        target_label: __metrics_path__
        regex: (.+)
      - source_labels: [__address__, __meta_kubernetes_pod_annotation_prometheus_io_port]
        action: replace
        regex: ([^:]+)(?::\d+)?;(\d+)
        replacement: $1:$2
        target_label: __address__

    - job_name: 'dapr'
      kubernetes_sd_configs:
      - role: pod
      relabel_configs:
      - source_labels: [__meta_kubernetes_pod_label_app]
        action: keep
        regex: dapr
```

### Grafana Dashboards

**Pre-configured Dashboards**:
1. **Application Overview**: Request rate, latency, error rate
2. **Kubernetes Cluster**: Node resources, pod status, network traffic
3. **Dapr Metrics**: Pub/sub throughput, state operations, service invocations
4. **Database Performance**: Query latency, connection pool, cache hit rate
5. **Event Processing**: Event lag, processing rate, error rate

### Alerting Rules

**File**: `k8s/monitoring/alert-rules.yaml`

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: prometheus-alert-rules
  namespace: observability
data:
  alerts.yml: |
    groups:
    - name: application
      rules:
      - alert: HighErrorRate
        expr: rate(http_requests_total{status=~"5.."}[5m]) > 0.05
        for: 5m
        labels:
          severity: critical
        annotations:
          summary: "High error rate detected"
          description: "Error rate is {{ $value }} errors/sec"

      - alert: HighLatency
        expr: histogram_quantile(0.95, rate(http_request_duration_seconds_bucket[5m])) > 1
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "High latency detected"
          description: "P95 latency is {{ $value }} seconds"

      - alert: PodCrashLooping
        expr: rate(kube_pod_container_status_restarts_total[15m]) > 0
        for: 5m
        labels:
          severity: critical
        annotations:
          summary: "Pod is crash looping"
          description: "Pod {{ $labels.pod }} is restarting frequently"
```

## Security Configuration

### Network Policies

**File**: `k8s/security/network-policies.yaml`

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: default-deny-all
  namespace: default
spec:
  podSelector: {}
  policyTypes:
  - Ingress
  - Egress

---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: allow-frontend-to-api
  namespace: default
spec:
  podSelector:
    matchLabels:
      app: api-gateway
  policyTypes:
  - Ingress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          app: frontend-service
    ports:
    - protocol: TCP
      port: 80

---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: allow-services-to-postgres
  namespace: default
spec:
  podSelector:
    matchLabels:
      app: postgres
  policyTypes:
  - Ingress
  ingress:
  - from:
    - podSelector:
        matchLabels:
          tier: backend
    ports:
    - protocol: TCP
      port: 5432
```

### Pod Security Policies

**File**: `k8s/security/pod-security-policy.yaml`

```yaml
apiVersion: policy/v1beta1
kind: PodSecurityPolicy
metadata:
  name: restricted
spec:
  privileged: false
  allowPrivilegeEscalation: false
  requiredDropCapabilities:
    - ALL
  volumes:
    - 'configMap'
    - 'emptyDir'
    - 'projected'
    - 'secret'
    - 'downwardAPI'
    - 'persistentVolumeClaim'
  hostNetwork: false
  hostIPC: false
  hostPID: false
  runAsUser:
    rule: 'MustRunAsNonRoot'
  seLinux:
    rule: 'RunAsAny'
  fsGroup:
    rule: 'RunAsAny'
  readOnlyRootFilesystem: true
```

## Disaster Recovery

### Backup and Restore Procedures

**Backup Schedule**:
- **Databases**: Daily at 2 AM UTC
- **Configuration**: On every deployment
- **Volumes**: Daily at 3 AM UTC
- **Retention**: 30 days

**Restore Procedure**:
```bash
#!/bin/bash
# restore-from-backup.sh

# Download backup from Spaces
s3cmd get s3://todo-app-backups/postgres/postgres-backup-20260111.sql.gz

# Restore PostgreSQL
gunzip postgres-backup-20260111.sql.gz
kubectl exec -n postgres postgres-0 -- \
  psql -U todo_app todo_db < postgres-backup-20260111.sql

# Restore Redis
s3cmd get s3://todo-app-backups/redis/redis-backup-20260111.rdb
kubectl cp redis-backup-20260111.rdb redis/redis-0:/tmp/dump.rdb
kubectl exec -n redis redis-0 -- redis-cli --rdb /tmp/dump.rdb
```

### High Availability Configuration

**Multi-Zone Deployment**:
```yaml
# Node affinity for multi-zone distribution
affinity:
  podAntiAffinity:
    preferredDuringSchedulingIgnoredDuringExecution:
    - weight: 100
      podAffinityTerm:
        labelSelector:
          matchExpressions:
          - key: app
            operator: In
            values:
            - command-service
        topologyKey: topology.kubernetes.io/zone
```

## Cost Optimization

### Resource Optimization

1. **Right-sizing**: Monitor actual usage and adjust resource requests/limits
2. **Horizontal Pod Autoscaling**: Scale based on CPU/memory usage
3. **Cluster Autoscaling**: Add/remove nodes based on demand
4. **Spot Instances**: Use for non-critical workloads (not available on DOKS)
5. **Reserved Instances**: Commit to 1-year for 20% discount (DOKS)

### Cost Breakdown (Monthly)

**Minimum Production Setup**:
- Kubernetes Cluster (3 nodes): $72
- Load Balancer: $12
- Block Storage (150 GB): $15
- Spaces (Backups, 250 GB): $5
- **Total**: ~$104/month

**Recommended Production Setup**:
- Kubernetes Cluster (5 nodes): $240
- Load Balancer: $12
- Block Storage (500 GB): $50
- Spaces (Backups, 500 GB): $5
- **Total**: ~$307/month

**External Services** (Optional):
- Redpanda Cloud (Free tier): $0
- Neon Postgres (Free tier): $0
- OpenAI API (Pay-as-you-go): ~$50-100/month
- **Total with External Services**: ~$357-407/month

## Deployment Checklist

### Pre-Deployment

- [ ] DigitalOcean account created
- [ ] Kubernetes cluster provisioned
- [ ] kubectl configured
- [ ] Helm installed
- [ ] Domain registered and DNS configured
- [ ] SSL certificates requested
- [ ] Secrets created (database passwords, API keys)
- [ ] External services configured (Redpanda, Neon, OpenAI)

### Deployment

- [ ] Install Dapr runtime
- [ ] Deploy Dapr components
- [ ] Deploy databases (PostgreSQL, Redis)
- [ ] Deploy application services
- [ ] Deploy ingress controller
- [ ] Deploy cert-manager
- [ ] Deploy monitoring stack
- [ ] Configure autoscaling
- [ ] Configure backups

### Post-Deployment

- [ ] Verify all pods running
- [ ] Test API endpoints
- [ ] Verify TLS certificates
- [ ] Check monitoring dashboards
- [ ] Test alerting
- [ ] Perform load testing
- [ ] Document runbooks
- [ ] Train team on operations

## References

- [DigitalOcean Kubernetes Documentation](https://docs.digitalocean.com/products/kubernetes/)
- [Kubernetes Best Practices](https://kubernetes.io/docs/concepts/configuration/overview/)
- [Dapr on Kubernetes](https://docs.dapr.io/operations/hosting/kubernetes/)
- [Helm Charts](https://helm.sh/docs/)
- [Cert-Manager Documentation](https://cert-manager.io/docs/)
