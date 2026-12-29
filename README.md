# E-learning login

A small Flask app with separate student and teacher sign-in, sessions and a personal home page. It is a starting point for an e-learning site.

## Run it

```bash
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 and use a demo account:

| Role | Username | Password |
| --- | --- | --- |
| Student | `student1` | `password1` |
| Teacher | `teacher1` | `password2` |

These accounts are for the demo only. Real use needs a database with hashed passwords.

## Test it

```bash
pip install pytest
pytest
```
