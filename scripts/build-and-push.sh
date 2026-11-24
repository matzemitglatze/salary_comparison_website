#!/bin/bash
set -e

# ============================================
# Build und Push: Salary Comparison Website Images
# ============================================
# Eigenständiges Deployment für salary_comparison_website
# ============================================

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"
cd "$PROJECT_DIR"

# Konfiguration
REGISTRY="ghcr.io/matzemitglatze/salary_comparison_website"
VERSION=${1:-latest}

echo "=== Building Salary Comparison Website Images ==="

# Prüfen ob Docker läuft
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker ist nicht verfügbar oder läuft nicht"
    exit 1
fi

# Prüfen ob bei GHCR angemeldet
if ! grep -q "ghcr.io" ~/.docker/config.json 2>/dev/null; then
    echo "⚠️  Nicht bei GHCR angemeldet. Führe aus:"
    echo "   cat ~/.ghcr_token | docker login ghcr.io -u matzemitglatze --password-stdin"
    exit 1
fi

# Backend Image
echo "🏗️  Baue Backend..."
docker buildx build --platform linux/amd64 \
    -t "${REGISTRY}/backend:${VERSION}" \
    -f backend/Dockerfile.prod \
    ./backend/ \
    --push

# VITE_API_URL aus .env.prod lesen
if [ -f ".env.prod" ]; then
    VITE_API_URL=$(grep '^VITE_API_URL=' .env.prod | cut -d'=' -f2-)
fi
VITE_API_URL=${VITE_API_URL:-https://www.somethingwithai.net/salary/api}
echo "📌 VITE_API_URL=${VITE_API_URL}"

# Apache (Frontend) Image
echo "🏗️  Baue Apache (Frontend)..."
docker buildx build --platform linux/amd64 \
    -t "${REGISTRY}/apache:${VERSION}" \
    -f frontend/Dockerfile.apache \
    --build-arg VITE_API_URL="${VITE_API_URL}" \
    ./frontend/ \
    --push

echo ""
echo "✅ Salary Comparison Website Images erfolgreich gepusht!"
echo "🔍 Images verfügbar unter: https://github.com/matzemitglatze?tab=packages"
echo ""
echo "Nächster Schritt: Auf dem Production-Server ausführen:"
echo "   cd /opt/salary_comparison_website"
echo "   ./scripts/prod.sh"
