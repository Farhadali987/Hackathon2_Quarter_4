#!/bin/bash
set -e

BASE_URL=$1

if [ -z "$BASE_URL" ]; then
  echo "Usage: ./smoke-tests.sh <base-url>"
  exit 1
fi

echo "🧪 Running smoke tests against $BASE_URL"

# Health check
echo "✓ Testing health endpoint..."
curl -f "$BASE_URL/health" || exit 1

# API availability
echo "✓ Testing API availability..."
curl -f "$BASE_URL/api/v1/tasks" -H "Authorization: Bearer test-token" || exit 1

# Create task
echo "✓ Testing task creation..."
TASK_ID=$(curl -s -X POST "$BASE_URL/api/v1/tasks" \
  -H "Authorization: Bearer test-token" \
  -H "Content-Type: application/json" \
  -d '{"title":"Smoke test task","priority":"high"}' \
  | jq -r '.id')

if [ -z "$TASK_ID" ] || [ "$TASK_ID" == "null" ]; then
  echo "❌ Task creation failed"
  exit 1
fi

echo "✓ Task created: $TASK_ID"

# Retrieve task
echo "✓ Testing task retrieval..."
curl -f -H "Authorization: Bearer test-token" \
  "$BASE_URL/api/v1/tasks/$TASK_ID" || exit 1

echo ""
echo "✅ All smoke tests passed!"
