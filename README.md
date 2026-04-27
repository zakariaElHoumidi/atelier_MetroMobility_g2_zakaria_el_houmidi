# MetroMobility — Projet E-commerce Django

Une application web e-commerce de pièces et équipements pour voitures et motos, développée avec Django, couvrant les ateliers 1 à 5.

### Étapes

python -m venv venv
venv\Scripts\activate

pip install django pillow faker django-crispy-forms crispy-bootstrap5 psycopg2

python manage.py migrate

python manage.py fake_data

python manage.py runserver

## Accès à l'application

Accueil                     → http://127.0.0.1:8000/
Catalogue produits          → http://127.0.0.1:8000/products/
Détail produit              → http://127.0.0.1:8000/products/product/1
Panier                      → http://127.0.0.1:8000/cart/
Inscription                 → http://127.0.0.1:8000/users/signup/
Connexion                   → http://127.0.0.1:8000/users/login
Déconnexion                 → http://127.0.0.1:8000/users/logout
Administration              → http://127.0.0.1:8000/admin/