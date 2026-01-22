# Pizza API Challenge

This repo contains a Flask API for a Pizza/Restaurant domain and a React frontend (client folder).

Key files:
- server/app.py - Flask application factory and routes (also exports `app` for tests)
- server/models.py - SQLAlchemy models and relationships
- server/seed.py - script to seed the database with sample data
- wsgi.py - WSGI entrypoint

Setup (from the project root):
1. Install Python dependencies:
   pipenv install
   pipenv shell

2. Install frontend deps (if you want to run the React client):
   npm install --prefix client

3. Initialize database (if not already initialized):
   export FLASK_APP=server.app
   flask db init
   flask db migrate -m "initial"
   flask db upgrade

4. Seed the database:
   python server/seed.py

5. Run the API:
   python server/app.py
   The API runs on http://localhost:5555 by default.

Routes implemented:
- GET /restaurants
- GET /restaurants/<int:id>
- DELETE /restaurants/<int:id>
- GET /pizzas
- POST /restaurant_pizzas

See the assignment prompt for exact response shapes and the Postman collection included with the repo.