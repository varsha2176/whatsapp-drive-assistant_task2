#!/bin/bash

# WhatsApp Google Drive Assistant Setup Script
echo "🚀 Setting up WhatsApp Google Drive Assistant..."

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

# Create necessary directories
echo "📁 Creating directories..."
mkdir -p workflows ssl logs

# Copy environment file
if [ ! -f .env ]; then
    echo "📝 Creating .env file from template..."
    cp .env.sample .env
    echo "⚠️  Please edit .env file with your actual credentials before proceeding."
    echo "   Required: TWILIO_*, GOOGLE_*, OPENAI_API_KEY, AUDIT_SHEET_ID"
    read -p "Press Enter after updating .env file..."
fi

# Build and start services
echo "🏗️  Building Docker containers..."
docker-compose build

echo "🚀 Starting services..."
docker-compose up -d

# Wait for n8n to be ready
echo "⏳ Waiting for n8n to start..."
sleep 30

# Check if n8n is running
if curl -f http://localhost:5678/healthz > /dev/null 2>&1; then
    echo "✅ n8n is running successfully!"
    echo "🌐 Access n8n at: http://localhost:5678"
    echo "👤 Username: admin"
    echo "🔑 Password: Check your .env file"
    echo ""
    echo "📋 Next steps:"
    echo "1. Configure Google Drive OAuth2 credentials in n8n"
    echo "2. Set up Twilio WhatsApp webhook URL"
    echo "3. Create audit log Google Sheet"
    echo "4. Test the workflow with WhatsApp messages"
else
    echo "❌ n8n failed to start. Check logs with: docker-compose logs n8n"
fi

echo "📖 For detailed setup instructions, see README.md"
