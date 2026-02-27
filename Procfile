web: python manage.py collectstatic --noinput && python manage.py migrate --noinput && gunicorn frota_manutencao.wsgi --bind 0.0.0.0:$PORT --workers 2 --log-file -
