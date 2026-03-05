#!/bin/bash

# Setup script ausführen um Media-Dateien zu kopieren
echo "Running setup script..."
if [ -f "../scripts/setup.sh" ]; then
    bash ../scripts/setup.sh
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
            host=os.environ.get('DB_HOST', 'shared_mysql'),
            user=os.environ.get('DB_USER', 'salary_user'), 
            passwd=os.environ.get('DB_PASSWORD', 'salary_pass_change_me'),
            db=os.environ.get('DB_NAME', 'salary_comparison')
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

echo "Ensuring migrations directories exist..."
mkdir -p cities/migrations
mkdir -p comparison/migrations  
mkdir -p core/migrations
touch cities/migrations/__init__.py
touch comparison/migrations/__init__.py
touch core/migrations/__init__.py

echo "Creating migrations..."
python manage.py makemigrations

echo "Running migrations..."
python manage.py migrate

echo "Loading initial data..."
python manage.py load_initial_data

echo "Starting server..."
python manage.py runserver 0.0.0.0:8000