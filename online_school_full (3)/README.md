# Online School — Full Project (Tasks 1–5)

Includes:
- Task 1: Accounts (register/login/logout, roles)
- Task 2: Teacher course creation
- Task 3: Course management (edit/delete by owner)
- Task 4: Course listing with filter + pagination
- Task 5: Admin Dashboard (weekly/monthly stats, top courses/students, sales)

## Quickstart
```bash
python -m venv venv
venv\Scripts\activate   # Windows
# source venv/bin/activate   # Linux/Mac

pip install -r requirements.txt

python manage.py makemigrations accounts courses enrollments
python manage.py migrate

python manage.py seed_demo   # optional demo data
python manage.py createsuperuser   # optional

python manage.py runserver
```
