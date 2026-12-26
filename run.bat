@echo off
echo ===================================================
echo Starting TenderSetu Python Django Website
echo ===================================================
echo.

python -m pip install -r requirements.txt
python manage.py migrate
echo.
echo Starting development server...
echo Open your browser at: http://127.0.0.1:8000/
echo.
python manage.py runserver 8000
pause
