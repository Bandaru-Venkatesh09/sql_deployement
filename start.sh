python manage.py collectstatic --noinput 
python manage.py migrate --noinput 
gunicorn sql_deployement.wsgi:application --bind 0.0.0.0:$PORT 