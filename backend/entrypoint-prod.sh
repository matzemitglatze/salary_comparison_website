#!/bin/bash
set -e

# Fix permissions for bind-mounted volumes (running as root)
echo "Fixing volume permissions..."
chown -R django:django /app/media /app/staticfiles /app/logs 2>/dev/null || true

# Copy seed media into empty volume (preserves existing files)
if [ -d /app/media_seed ]; then
    cp -rn /app/media_seed/* /app/media/ 2>/dev/null || true
fi

# Wait for database to be ready
echo "Waiting for database..."
python << END
import time
import MySQLdb
import os
import sys

for _ in range(30):
    try:
        conn = MySQLdb.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER', 'salary_user'),
            passwd=os.environ.get('DB_PASSWORD', ''),
            db=os.environ.get('DB_NAME', 'salary_db'),
            port=int(os.environ.get('DB_PORT', '3306')),
            ssl_mode=os.environ.get('DB_SSL_MODE', 'REQUIRED')
        )
        conn.close()
        print("Database is ready!")
        break
    except:
        print("Database not ready, waiting...")
        time.sleep(2)
else:
    print("Database connection failed!")
    sys.exit(1)
END

echo "Running migrations..."
python manage.py migrate --noinput

echo "Loading initial data..."
python manage.py load_initial_data

echo "Collecting static files..."
python manage.py collectstatic --noinput

echo "Starting Gunicorn..."
exec gosu django gunicorn salary_backend.wsgi:application --bind 0.0.0.0:8002 --workers 2
