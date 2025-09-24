# Django Auctions Project

This is a Django-based web application for online auctions. Users can register, create listings, place bids, comment on listings, and more.

## Features

- User registration and authentication
- Create new auction listings
- Browse active auctions
- View listing details
- Place bids on active listings
- Add comments to listings
- Watchlist feature
- Categorization of listings
- Close auctions (by owner)

## Getting Started

These instructions will help you get a copy of the project up and running on your local machine.

### Prerequisites

- Python 3.8+
- pip (Python package manager)
- Virtual environment tool (recommended, e.g. `venv`)

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/LegalnyPoeta/Web-Programming-Course.git
   cd Web-Programming-Course
   ```

2. **Create and activate a virtual environment (recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate      # On Linux/Mac
   venv\Scripts\activate         # On Windows
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Apply migrations:**
   ```bash
   python manage.py migrate
   ```

5. **(Optional) Load sample data:**

   This project includes a fixture with sample data so you can explore the app with pre-filled auctions, categories, and more.

   ```bash
   python manage.py loaddata sample_data.json
   ```

6. **Create a superuser (optional, for admin):**
   ```bash
   python manage.py createsuperuser
   ```

7. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

8. **Open your browser and go to:**  
   [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

---

## Project Structure

- `auctions/` - main Django app with models, views, templates, etc.
- `sample_data.json` - fixture with sample listings and categories.
- `requirements.txt` - Python dependencies.
- `.gitignore` - files and directories ignored by Git.

## Customization

- You can modify or add new fixtures by editing and re-dumping data:
  ```bash
  python manage.py dumpdata --exclude auth.permission --exclude contenttypes > sample_data.json
  ```
---