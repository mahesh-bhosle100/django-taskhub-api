

- API-first authentication:
  - `POST /api/account/register/`
  - `POST /api/token/`, `POST /api/token/refresh/`
  - `POST /api/account/email/verify/request/`
  - `GET /api/account/email/verify/confirm/`
  - `POST /api/account/password/forgot/`
  - `POST /api/account/password/reset/confirm/`

- Query optimization in API views with `select_related` and `prefetch_related`.
- API filters/search/order/pagination and user throttling.
- Full test suite for auth, permissions, CRUD, pagination, filters, throttling.

- `users/`: custom user model + roles.
- `account/`: HTML auth + API auth flows.
- `todo/`: web task views + REST APIs.

install -r requirements.txt
```
..\env\Scripts\python.exe manage.py makemigrations
..\env\Scripts\python.exe manage.py migrate
```

..\env\Scripts\python.exe manage.py runserver


 `.env.example`. Main keys:
- `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`
- `DB_ENGINE`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`
- `DEFAULT_FROM_EMAIL`, `EMAIL_BACKEND`, `FRONTEND_BASE_URL`
- `PAGE_SIZE`, `THROTTLE_USER_RATE`, `THROTTLE_ANON_RATE`


1. Register:
```http
POST /api/account/register/


{
  "username": "rahul",
  "email": "rahul@example.com",
  "phone": "9999999999",
  "password": "Rahul@12345",
  "password2": "Rahul@12345"
}
```


```http
POST /api/token/
```
```json
{
  "username": "rahul",
  "password": "Rahul@12345"
}
```

```http
POST /api/categories/
POST /api/tags/
Authorization: Bearer <access>
```

```http
POST /api/tasks/
Authorization: Bearer <access>
```
```json
{
  "title": "Finish docs",
  "description": "Publish API docs",
  "priority": "high",
  "category": "Work",
  "tags": ["urgent"],
  "completed": false
}
```

- `GET/POST /api/tasks/`
- `GET/PUT/PATCH/DELETE /api/tasks/<id>/`
- `GET /api/tasks/trash/`
- `POST /api/tasks/<id>/restore/`
- `GET/POST /api/categories/`
- `GET/POST /api/tags/`

filtering / Search / Ordering / Pagination
- Filter examples:
  - `/api/tasks/?completed=true`
  - `/api/tasks/?priority=high`
  - `/api/tasks/?category__name=Work`
  - `/api/tasks/?tags__name=urgent`
- Search:
  - `/api/tasks/?search=docs`
- Ordering:
  - `/api/tasks/?ordering=-created_at`
  - `/api/tasks/?ordering=due_date`
- Pagination:
  - `/api/tasks/?page=2&page_size=10`

- `admin`: full visibility (all tasks), management operations.
- `manager`: full visibility (all tasks), management operations.
- `user`: only own tasks.
- Object-level access for task detail/update/delete enforced by owner-or-admin rule.

- Email verification and password reset links are sent using configured email backend.
- Default is console backend, so links appear in server logs.


..\env\Scripts\python.exe manage.py test
```

- Account API + web auth tests
- Task API CRUD, permissions, pagination, filters, soft delete/restore
- Throttling behavior
- User role tests

/api/account/register/
/api/token/
/api/token/refresh/
/api/account/email/verify/request/
/api/account/password/forgot/
/api/tasks/
/api/categories/
 /api/tags/