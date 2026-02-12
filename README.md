# Pet-Grooming-Disease-Detection (PawSprout)

Web app for pet grooming booking plus disease detection and vet appointment booking.

## Features
- User registration and login
- Browse grooming shops and book appointments
- View appointment history and status
- Shop owner dashboard to manage appointments
- Disease detection workflow and vet booking
- Django admin for management

## Project Structure (Key Paths)
- `grooming/` Django app (templates, static assets, views)
- `disease_detection/` Django app (disease detection flow)
- `pawsprout/` Django project settings
- `manage.py`

## Documentation
- `DESIGN_RESTRUCTURING_SUMMARY.md`
- `DESIGN_GUIDE.md`
- `DESIGN_SYSTEM.md`
- `QUICK_REFERENCE.md`
- `IMPLEMENTATION_CHECKLIST.md`

## Local Setup (Typical)
```bash
python -m venv venv
venv\Scripts\activate
python manage.py migrate
python manage.py runserver
```

## Notes
- `db.sqlite3` and `media/` are ignored by git.
- Static assets live under `grooming/static/`.
