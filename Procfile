release: python manage.py migrate --noinput && python manage.py deploy_setup
web: python manage.py collectstatic --noinput && gunicorn config.wsgi:application --workers 3 --log-file -
