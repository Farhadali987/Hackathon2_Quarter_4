#!/bin/bash
set -e

echo "🚀 Setting up Redpanda Cloud for Todo App"

# Configuration
REDPANDA_CLUSTER_NAME="todo-app-cluster"
REDPANDA_REGION="us-east-1"

# Topics to create
TOPICS=(
  "task-events:6:3"
  "reminder-events:3:3"
  "user-events:3:3"
  "dead-letter-queue:2:3"
)

echo "📋 Creating Redpanda Cloud topics..."

for topic_config in "${TOPICS[@]}"; do
  IFS=':' read -r topic partitions replication <<< "$topic_config"

  echo "Creating topic: $topic (partitions: $partitions, replication: $replication)"

  rpk topic create "$topic" \
    --partitions "$partitions" \
    --replicas "$replication" \
    --config retention.ms=2592000000 \
    --config compression.type=snappy \
    --config cleanup.policy=delete
done

echo "✅ Redpanda topics created successfully!"

echo ""
echo "📊 Topic List:"
rpk topic list

echo ""
echo "🔑 Next Steps:"
echo "1. Copy your Redpanda Cloud connection details"
echo "2. Update phase5-cloud-native/dapr/components/pubsub-redpanda.yaml with your broker URL"
echo "3. Create Kubernetes secret with credentials:"
echo "   kubectl create secret generic redpanda-credentials \\"
echo "     --from-literal=username=YOUR_USERNAME \\"
echo "     --from-literal=password=YOUR_PASSWORD \\"
echo "     --namespace=dapr-system"
echo ""
echo "4. Test connection:"
echo "   rpk topic produce task-events --brokers YOUR_BROKER_URL"
