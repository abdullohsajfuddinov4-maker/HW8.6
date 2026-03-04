# FastAPI CRUD + Signup (Postman uchun)

## 1) Ishga tushirish

### Talablar
- Python 3.10+
- PostgreSQL ishlayotgan bo'lishi kerak

### O'rnatish
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install python-dotenv
```


### Serverni ishga tushirish
```bash
uvicorn main:app --reload
```

Server: `http://127.0.0.1:8000`

## 2) Postman testlar
Base URL: `http://127.0.0.1:8000`
Header: `Content-Type: application/json`

### 1. Root
- Method: `GET`
- URL: `/`

### 2. Signup
- Method: `POST`
- URL: `/auth/signup`
- Body (raw JSON):
```json
{
  "name": "Ali Valiyev",
  "age": 20,
  "username": "ali12345",
  "email": "ali@mail.com",
  "password": "12345"
}
```

### 3. Book create
- Method: `POST`
- URL: `/books/`
- Body (raw JSON):
```json
{
  "name": "FastAPI Book",
  "description": "Boshlang'ich kitob",
  "price": 120000
}
```

### 4. Book list
- Method: `GET`
- URL: `/books/`

### 5. Book by id
- Method: `GET`
- URL: `/books/1`

### 6. Book update
- Method: `PUT`
- URL: `/books/1`
- Body (raw JSON):
```json
{
  "name": "FastAPI Book 2",
  "description": "Yangilangan",
  "price": 150000
}
```

### 7. Book delete
- Method: `DELETE`
- URL: `/books/1`

## 3) Tez-tez uchraydigan xatolar

### `RuntimeError: avval database ulab oling`
- `.env` ichida `DATABASE_URL` to'g'ri yozilganini tekshiring
- `DATABASE_URL = ...` emas, `DATABASE_URL=...` bo'lishi kerak
- Postgres ishga tushgan bo'lishi kerak

### `connection refused`
- PostgreSQL porti (`5432`) va user/password ni tekshiring
