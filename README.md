# Library Project — Django Web Labs 📚

A Django web application built step by step during the **Web Development** course labs.
It starts with HTML5 and CSS pages, then moves to Django models, ORM queries, aggregations, and full CRUD (Create, Read, Update, Delete) for books.

## What Each Lab Covers

| Lab | Topic | Pages |
| :---: | :--- | :--- |
| 1 | HTTP, TCP and UDP traffic analysis | `Lab1/` (report and screenshots) |
| 4–6 | HTML5 pages, forms and CSS styling | `/books/`, `/books/aboutus/`, `/books/list_books/`, `/books/html5/links/`, `/books/html5/text/formatting/`, `/books/html5/listing/`, `/books/html5/tables/`, `/books/search/` |
| 7 | Django models and ORM queries | `/books/simple/query/`, `/books/complex/query/` |
| 8 | Q objects, ordering, aggregation | `/books/lab8/task1/` … `/books/lab8/task7/` |
| 9 | Aggregation and annotation across related models | `/books/lab9/task1/` … `/books/lab9/task6/` |
| 10 (Part 1) | CRUD with plain HTML forms | `/books/lab9_part1/listbooks` |
| 10 (Part 2) | CRUD with Django `ModelForm` | `/books/lab9_part2/listbooks` |

## Data Model

```
Publisher 1 ──── * Book * ──── * Author
                  (title, author, price, edition, quantity, pubdate, rating)

Address 1 ──── * Student
```

## Project Structure

```
libraryprojectv/
├── manage.py
├── libraryprojectv/        # project settings and root URLs
└── apps/
    ├── bookmodule/         # models, views, URLs, forms and tests for books
    ├── usermodule/         # placeholder app for users
    ├── templates/          # base layout, header/footer and lab pages
    └── static/             # CSS and images
```

## How to Run
Requires **Python 3.12+**.

```bash
git clone https://github.com/Yosef-ALmutiri/libraryprojectv.git
cd libraryprojectv
pip install -r requirements.txt
cd libraryprojectv
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Then open <http://127.0.0.1:8000/books/>.
Add publishers, authors and books from the admin panel at <http://127.0.0.1:8000/admin/>, or from the CRUD pages of Lab 10.

## Running the Tests

```bash
cd libraryprojectv
python manage.py test
```

## Tools
Python · Django · SQLite · HTML5 · CSS

## Author
**Yosef Almutiri** — [GitHub](https://github.com/Yosef-ALmutiri)
