#!/bin/bash

# Setup script für Salary Comparison Website
# Dieses Skript wird beim Docker-Start aufgerufen um die Medien zu kopieren

echo "📁 Setting up media files..."

# Erstelle die Media-Verzeichnisse wenn nicht vorhanden
mkdir -p backend/media
mkdir -p frontend/public/media

# Kopiere das Top-Image vom Backend zum Frontend
if [ -f "backend/media/salary_comparison_top_image.png" ]; then
    cp backend/media/salary_comparison_top_image.png frontend/public/media/
    echo "✓ Top image copied to frontend/public/media/"
else
    echo "⚠ Warning: salary_comparison_top_image.png not found in backend/media/"
fi

echo "✓ Setup complete"
