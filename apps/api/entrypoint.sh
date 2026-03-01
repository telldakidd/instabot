#!/bin/bash
set -e

echo "Waiting for database..."
while ! pg_isready -h db -p 5432 -U agencyforge -q 2>/dev/null; do
    sleep 1
done
echo "Database is ready."

echo "Running migrations..."
cd /app
alembic upgrade head

echo "Seeding database..."
python -c "from seed import seed; seed()" || true

echo "Starting API server..."
exec uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
