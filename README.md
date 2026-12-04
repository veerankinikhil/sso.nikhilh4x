# NIKHILH4X · SSO OTP Console

A clean Flask frontend and environment-configured proxy for **NIKHILH4X**.
No upstream backend URL or backend implementation is stored in this repository.

## Configuration

Set the `BACKEND_URL` environment variable in your hosting provider (or local shell) before starting the app:

```bash
export BACKEND_URL="https://your-private-backend.example.com"
```

## Local Setup

```bash
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000/`.

## Production Start Command

```bash
gunicorn app:app
```
