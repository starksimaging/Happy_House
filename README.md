# Happy House Chinese Restaurant

Happy House is a simple beginner-friendly Django website for a Chinese restaurant. It includes a modern landing page, a menu page, and a basic shopping cart that stores items in Django sessions.

This project is intentionally small and readable, so it is useful for learning Django basics.

## Features

- Django project with one main app: `restaurant`
- Bootstrap 5 styling
- Responsive restaurant landing page
- Menu items stored in a Django model
- Optional menu item images
- Basic session-based cart
- Add, increase, decrease, remove, and clear cart actions
- Django messages for cart feedback
- No login, checkout, payment, Stripe, email, or user accounts

## Project Structure

```text
HappyHouse/
├── manage.py
├── db.sqlite3
├── happyhouse_project/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── restaurant/
    ├── admin.py
    ├── apps.py
    ├── models.py
    ├── urls.py
    ├── views.py
    ├── migrations/
    │   └── 0001_initial.py
    ├── templates/
    │   └── restaurant/
    │       ├── home.html
    │       ├── menu.html
    │       └── cart.html
    └── static/
        └── restaurant/
            └── css/
                └── styles.css
```

## Main Pages

- Homepage: `http://127.0.0.1:8000/`
- Menu page: `http://127.0.0.1:8000/menu/`
- Cart page: `http://127.0.0.1:8000/cart/`
- Django admin: `http://127.0.0.1:8000/admin/`


## Admin username: jonstarks
## password: mythx1138

## Push to Github

git add .
git commit -m "Added cart system"
git push

## Setup

This project uses the existing Conda environment named `myworld_env`.

Activate the environment:

```bash
conda activate myworld_env
```

Run database migrations:

```bash
python manage.py migrate
```

Start the development server:

```bash
python manage.py runserver
```

Then open:

```text
http://127.0.0.1:8000/
```

You can also run commands without activating the environment:

```bash
conda run -n myworld_env python manage.py runserver
```

## Creating Menu Items

Menu items are stored in the `MenuItem` model.

Each menu item has:

- `name`
- `description`
- `price`
- `category`
- optional `image`
- `available`

To add menu items through the Django admin, create an admin user:

```bash
python manage.py createsuperuser
```

Start the server, visit `http://127.0.0.1:8000/admin/`, log in, and add menu items under `Menu items`.

Only menu items marked as available appear on the public menu page.

## Admin Login

Local admin username:

```text
jonstarks
```

Do not store the admin password in this README. Keep it private, or reset it locally if needed:

```bash
python manage.py changepassword jonstarks
```

## Ordering Flow

1. A visitor opens the menu page.
2. Available menu items appear as Bootstrap cards.
3. The visitor clicks `Add to Cart`.
4. The item ID and quantity are stored in `request.session['cart']`.
5. The cart page reads item details from the database.
6. The visitor can increase quantity, decrease quantity, remove one item, or clear the full cart.

Prices use Django `DecimalField` values from the database, and totals are calculated with Python `Decimal` values.

## Important Files

### `restaurant/models.py`

Defines the `MenuItem` model used for the restaurant menu.

### `restaurant/admin.py`

Registers `MenuItem` so menu items can be managed in the Django admin.

### `restaurant/views.py`

Contains the homepage, menu page, cart page, and cart action views.

The cart views keep data simple by storing only item IDs and quantities in the session.

### `restaurant/urls.py`

Defines all restaurant app routes, including named routes for menu and cart actions.

### `restaurant/templates/restaurant/home.html`

The restaurant landing page.

### `restaurant/templates/restaurant/menu.html`

Displays available menu items as Bootstrap cards.

### `restaurant/templates/restaurant/cart.html`

Displays cart items, quantities, line totals, the cart total, and cart action buttons.

### `restaurant/static/restaurant/css/styles.css`

Custom styling for the warm red, black, and gold restaurant design.

### `happyhouse_project/settings.py`

Registers the `restaurant` app and configures static and media files.

### `happyhouse_project/urls.py`

Connects the project URLs to the restaurant app and serves uploaded media files during local development.

## Useful Commands

Run Django checks:

```bash
python manage.py check
```

Create migrations after changing models:

```bash
python manage.py makemigrations
```

Apply migrations:

```bash
python manage.py migrate
```

Start the server:

```bash
python manage.py runserver
```

## Notes

This is a learning project, so the ordering process stops at the cart. It does not include checkout, payments, customer accounts, emails, or order history yet.
