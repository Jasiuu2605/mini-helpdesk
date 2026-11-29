# Mini Helpdesk

A lightweight ticket management application built with **Python and Django**.

Mini Helpdesk is a small, server-rendered web application for handling technical support requests. It supports creating, viewing, editing, and deleting tickets, as well as tracking ticket status and priority.

This project was built to practice Django backend fundamentals: relational data modeling, ORM operations, database migrations, form validation, HTTP request handling, and automated testing.

## Tech Stack

| Technology | Purpose |
| --- | --- |
| Python 3.13 | Programming language |
| Django 5.2 LTS | Web framework |
| SQLite | Development database |
| Django ORM | Database access and persistence |
| Django Templates | Server-side HTML rendering |
| HTML5 / CSS3 | User interface |
| Django Test Framework | Automated tests |

The project does not require a separate frontend framework or a REST API.

## Features

- **Ticket CRUD:** Create, list, view, update, and delete tickets.
- **Status tracking:** New, In Progress, and Closed. New tickets default to **New**.
- **Priorities:** Low, Medium, and High. New tickets default to **Medium**.
- **Ticket details:** Title, description, status, priority, and creation date.
- **Deletion confirmation:** A dedicated confirmation page before deletion.
- **Form validation:** Required fields, maximum title length, and allowed status/priority choices using `ModelForm`.
- **Django Admin:** Built-in administrative interface for managing ticket records.
- **Responsive interface:** Shared layout, ticket table, and color-coded status and priority labels.

## Project Structure

```text
mini-helpdesk/
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── tickets/
│   ├── migrations/
│   ├── templates/
│   │   └── tickets/
│   │       ├── ticket_list.html
│   │       ├── ticket_detail.html
│   │       ├── ticket_form.html
│   │       └── ticket_confirm_delete.html
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── templates/
│   └── base.html
├── static/
│   └── css/
│       └── style.css
├── .gitignore
├── manage.py
└── requirements.txt
```

### How it works

The application follows Django's **Model–Template–View (MTV)** pattern:

1. URL patterns route requests to view functions.
2. Views use the `Ticket` model and Django ORM to retrieve or modify data.
3. `TicketForm` handles form input and validation for creating and updating tickets.
4. Django templates generate HTML responses using data supplied by views.

For ticket creation and editing, the same template handles both `GET` (display form) and `POST` (validate and save), while different URLs select the appropriate view.

## Getting Started

### Requirements

- Python 3.13
- pip
- Git

### 1. Clone the repository

```bash
git clone <repository-url>
cd mini-helpdesk
```

Replace `<repository-url>` with this repository's GitHub clone URL.

### 2. Create and activate a virtual environment

```bash
python3.13 -m venv .venv
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows (PowerShell)**

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Create the local database

```bash
python manage.py migrate
```

Django applies the migrations and creates the local `db.sqlite3` database. No database server setup is required.

### 5. Start the application

```bash
python manage.py runserver
```

Visit **http://127.0.0.1:8000/tickets/**.

### 6. Optional: Access Django Admin

Create a local administrator account:

```bash
python manage.py createsuperuser
```

Then visit **http://127.0.0.1:8000/admin/** and log in with the account you created.

## Routes

| HTTP method | Route | Purpose |
| --- | --- | --- |
| GET | `/tickets/` | List tickets |
| GET | `/tickets/new/` | Show the creation form |
| POST | `/tickets/new/` | Create a ticket |
| GET | `/tickets/<id>/` | View ticket details |
| GET | `/tickets/<id>/edit/` | Show the edit form |
| POST | `/tickets/<id>/edit/` | Update a ticket |
| GET | `/tickets/<id>/delete/` | Show deletion confirmation |
| POST | `/tickets/<id>/delete/` | Delete a ticket |
| GET | `/admin/` | Django Admin |

These are server-rendered routes, **not** REST API endpoints. Standard HTML forms use `GET` and `POST`.

## Automated Tests

Tests use Django's built-in `TestCase` and test client. They cover:

- Default ticket status and priority.
- Valid form submission and rejection of an empty title.
- Ticket list response and template selection.
- Displaying saved tickets in the list.
- Creating tickets through an HTTP `POST` request.
- Updating existing tickets without creating duplicates.
- Deleting tickets through an HTTP `POST` request.
- Returning HTTP 404 for a nonexistent ticket.
- Ensuring that opening the deletion confirmation page with `GET` does not delete the ticket.

Run all tests for the `tickets` app:

```bash
python manage.py test tickets
```

For verbose output:

```bash
python manage.py test tickets --verbosity=2
```

Django creates an isolated temporary test database, so the tests do not modify local development tickets.

## Development Scope and Limitations

Mini Helpdesk is an **educational MVP**, not a production-ready support platform.

The current version does **not** include:

- Authentication or authorization for ticket management pages.
- Per-user ticket ownership or assignment.
- Comments, attachments, or notifications.
- Search, filtering, or pagination.
- REST API endpoints.
- Production deployment configuration.

**Security note:** Ticket management pages are not access-controlled. Do not expose this version publicly or use it to store real support requests or sensitive data. The Django development server is intended for local development only.

## Potential Next Steps

The application may be extended in a future iteration with:

- User authentication and role-based permissions.
- Ticket assignment and activity history.
- Search, filters, sorting, and pagination.
- PostgreSQL support.
- REST API with Django REST Framework.
- CI for automated tests.

These features are deliberately out of scope for the initial MVP.

## Project Status

**Initial MVP complete locally.** Core ticket management, database migrations, templates, and automated tests have been implemented. The project is intended to remain small and may be expanded later.

## License

No license has been specified for this repository.
