# Ticket 4: JWT login, manual tests

Tested through Swagger UI at http://127.0.0.1:8000/docs on a fresh SQLite database
created with `alembic upgrade head`.

## Setup

1. Run `alembic upgrade head`.
2. Run `uvicorn app.main:app --reload`.
3. Register a user with `POST /auth/register`.
4. To test admin access, promote that user directly in the database, because
   registration always creates patients.

## Test cases

| # | Request | Expected | Actual |
|---|---------|----------|--------|
| 1 | POST /auth/register with a new email | 201 | |
| 2 | POST /auth/login with correct credentials | 200, access_token, token_type bearer | |
| 3 | POST /auth/login with correct email, wrong password | 401, Incorrect email or password | |
| 4 | POST /auth/login with an unknown email | 401, same message as test 3 | |
| 5 | GET /auth/me with a valid token | 200, the user, no password hash | |
| 6 | GET /auth/me with no token | 401, Not authenticated | |
| 7 | GET /admin/ping with a patient token | 403, Admin access required | |
| 8 | GET /admin/ping with no token | 401, Not authenticated | |
| 9 | GET /admin/ping with an admin token | 200, status admin ok | |

## Token helper checks (terminal)

| Check | Expected | Actual |
|-------|----------|--------|
| Create then decode a token | the user id | 5 |
| Decode a tampered token | None | None |
| Decode an expired token | None | None |

## Notes

- Wrong email and wrong password return the same 401 message, so the API does not
  reveal which emails are registered.
- Tokens expire after 30 minutes.
- SECRET_KEY has no default. The app refuses to start without it.
