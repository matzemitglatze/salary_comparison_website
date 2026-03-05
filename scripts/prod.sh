#!/bin/bash
set -e

# ============================================
# Production Deployment Script - Salary Comparison Website
# ============================================
# Führt docker compose pull und up aus
# Muss auf dem Production-Server ausgeführt werden
# ============================================

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"
cd "$PROJECT_DIR"

echo "=== Salary Comparison Website Production Deployment ==="

# Prüfe ob .env existiert
if [ ! -f ".env" ]; then
    echo "❌ .env Datei fehlt! Kopiere .env.example und passe sie an."
    exit 1
fi

# Aktuellsten Code laden
echo "📥 Pulling latest code..."
git pull origin main || git pull origin master || echo "⚠️ Git pull failed, continuing with current code"

# Bei GHCR anmelden falls nötig
if [ -f ~/.ghcr_token ]; then
    echo "🔐 Bei GitHub Container Registry anmelden..."
    cat ~/.ghcr_token | docker login ghcr.io -u matzemitglatze --password-stdin
fi

# Docker-System bereinigen (verhindert Speicherplatz-Probleme)
echo "🧹 Docker-System bereinigen..."
docker system prune -a -f

# Images pullen
echo "📥 Pulling images..."
docker compose -f docker-compose.prod.yml pull

# Container starten
echo "🚀 Starting containers..."
docker compose -f docker-compose.prod.yml up -d

# Status anzeigen
echo ""
echo "✅ Salary Comparison Website erfolgreich deployed!"
echo ""
docker compose -f docker-compose.prod.yml ps
