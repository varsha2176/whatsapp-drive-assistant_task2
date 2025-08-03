#!/bin/bash

# Test webhook endpoint
WEBHOOK_URL="http://localhost:5678/webhook/whatsapp-webhook"

echo "🧪 Testing WhatsApp webhook..."

# Test HELP command
curl -X POST "$WEBHOOK_URL" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "Body=HELP&From=whatsapp:+1234567890&MessageSid=test123"

echo ""
echo "✅ Test completed. Check n8n execution log for results."
