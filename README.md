# Salary Comparison Tool

Eine interaktive Webapplikation zum Vergleich von Gehältern und Lebenshaltungskosten in verschiedenen Städten weltweit.

## Features

- **Städtevergleich**: Vergleiche Gehälter zwischen zwei oder mehr Städten
- **Kaufkraftberechnung**: Automatische Berechnung der realen Kaufkraft
- **Mehrsprachig**: Unterstützung für DE, EN, FR, ES
- **Interaktive Visualisierungen**: Charts und Diagramme für bessere Übersicht
- **Responsive Design**: Optimiert für Desktop, Tablet und Mobile

## Technologie-Stack

### Backend
- Django 4.2+
- Django REST Framework
- PostgreSQL / MySQL
- Python 3.11+

### Frontend
- Vue 3
- TypeScript
- Tailwind CSS
- Vite

## Installation

### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

## Docker Deployment

```bash
docker-compose up -d
```

## Integration in home_website

Die Salary Comparison App kann über iframe in die home_website eingebunden werden:

```html
<iframe src="http://localhost:8005" width="100%" height="800px"></iframe>
```

## API Endpoints

- `GET /api/cities/` - Liste aller Städte
- `GET /api/cities/{id}/` - Stadt-Details
- `POST /api/compare/` - Städtevergleich durchführen
- `GET /api/statistics/` - Globale Statistiken

## Entwicklung

```bash
# Backend Tests
python manage.py test

# Frontend Tests
npm run test

# Linting
npm run lint
python manage.py check
```

## Lizenz

Proprietär - Alle Rechte vorbehalten
