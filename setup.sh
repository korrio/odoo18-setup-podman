#!/bin/bash

# Odoo 18 Setup Script for Thai Accounting Context
# =================================================

set -e

echo "🚀 Setting up Odoo 18 with Thai Business Context..."
echo ""

# Check if podman is installed
if ! command -v podman &> /dev/null; then
    echo "❌ Podman is not installed. Please install Podman first."
    exit 1
fi

# Check if podman-compose is installed
if ! command -v podman-compose &> /dev/null; then
    echo "⚠️  podman-compose not found. Installing..."
    pip3 install podman-compose || pip install podman-compose
fi

echo "📦 Pulling required images..."
podman pull docker.io/library/postgres:16-alpine
podman pull docker.io/odoo:18.0

echo ""
echo "🗄️  Starting PostgreSQL database..."
podman-compose up -d db

echo "⏳ Waiting for database to be ready..."
sleep 10

echo ""
echo "🏢 Starting Odoo 18 with Thai localization..."
podman-compose up -d odoo

echo ""
echo "⏳ Waiting for Odoo to initialize..."
sleep 15

echo ""
echo "✅ Odoo 18 setup complete!"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  🌐 Odoo Web Interface: http://localhost:8069"
echo "  🔧 Database: odoo-thai-accounting"
echo "  👤 Default Login: admin / admin"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "📋 Next Steps:"
echo "   1. Open http://localhost:8069 in your browser"
echo "   2. Create database with Thai localization"
echo "   3. Install Accounting & Finance modules"
echo "   4. Configure Thai Chart of Accounts"
echo ""
echo "🛑 To stop: podman-compose down"
echo "🔄 To restart: podman-compose restart"
echo "📊 View logs: podman-compose logs -f"
echo ""
