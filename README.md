# Healthcare Backend (Django + DRF + PostgreSQL + JWT)

## Quickstart

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env  # set proper DB credentials

# Create DB in PostgreSQL if not exists:
# psql -U postgres -c "CREATE DATABASE healthcare_db;"

python manage.py migrate
python manage.py runserver 0.0.0.0:8000
```

## API Endpoints

- POST /api/auth/register/
- POST /api/auth/login/
- POST /api/auth/refresh/

- POST /api/patients/  (auth)
- GET  /api/patients/  (auth)
- GET  /api/patients/<id>/  (auth, owner)
- PUT  /api/patients/<id>/  (auth, owner)
- DELETE /api/patients/<id>/ (auth, owner)

- POST /api/doctors/ (auth)
- GET  /api/doctors/
- GET  /api/doctors/<id>/ (auth)
- PUT  /api/doctors/<id>/ (auth)
- DELETE /api/doctors/<id>/ (auth)

- POST /api/mappings/ (auth)
- GET  /api/mappings/ (auth; only your patients)
- GET  /api/mappings/<patient_id>/ (auth; only your patient)
- DELETE /api/mappings/delete/<id>/ (auth; only if mapping is for your patient)

## Sample cURL

```bash
# Register
curl -X POST http://127.0.0.1:8000/api/auth/register/ -H "Content-Type: application/json" -d '{"name":"Alice","email":"alice@example.com","password":"Secret123!"}'

# Login
ACCESS=$(curl -s -X POST http://127.0.0.1:8000/api/auth/login/ -H "Content-Type: application/json" -d '{"email":"alice@example.com","password":"Secret123!"}' | python -c "import sys, json; print(json.load(sys.stdin)['access'])")

# Create Patient
curl -X POST http://127.0.0.1:8000/api/patients/ -H "Authorization: Bearer $ACCESS" -H "Content-Type: application/json" -d '{"name":"John Doe","age":30,"gender":"M","address":"123 Street"}'

# List Patients
curl -H "Authorization: Bearer $ACCESS" http://127.0.0.1:8000/api/patients/

# Create Doctor
curl -X POST http://127.0.0.1:8000/api/doctors/ -H "Authorization: Bearer $ACCESS" -H "Content-Type: application/json" -d '{"name":"Dr. Smith","specialization":"Cardiology","phone":"1234567890","email":"drsmith@example.com"}'

# Map
curl -X POST http://127.0.0.1:8000/api/mappings/ -H "Authorization: Bearer $ACCESS" -H "Content-Type: application/json" -d '{"patient":1,"doctor":1}'
```
