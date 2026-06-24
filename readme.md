# Authentification Google avec Django Allauth

Projet Django permettant l'authentification des utilisateurs via Google OAuth 2.0 grâce à django-allauth.

## Fonctionnalités

* Connexion avec Google
* Création automatique des comptes utilisateurs
* Gestion des sessions Django
* Déconnexion
* Accès aux informations utilisateur (nom, email)

## Technologies utilisées

* Python
* Django
* Django Allauth
* Google OAuth 2.0

## Installation

### 1. Cloner le projet

```bash
git clone <url-du-projet>
cd <nom-du-projet>
```

### 2. Créer un environnement virtuel

```bash
python -m venv venv
```

### 3. Activer l'environnement

Windows :

```bash
venv\Scripts\activate
```

Linux / Mac :

```bash
source venv/bin/activate
```

### 4. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 5. Appliquer les migrations

```bash
python manage.py migrate
```

### 6. Créer un superutilisateur

```bash
python manage.py createsuperuser
```

### 7. Lancer le serveur

```bash
python manage.py runserver
```

Le projet sera disponible à l'adresse :

```text
http://127.0.0.1:8000
```

---

## Configuration Google OAuth

Créer un projet sur Google Cloud Console.

### Authorized JavaScript Origins

```text
http://127.0.0.1:8000
```

### Authorized Redirect URI

```text
http://127.0.0.1:8000/accounts/google/login/callback/
```

Récupérer :

* Client ID
* Client Secret

---

## Configuration Django

### Installation

```bash
pip install django-allauth
```

### Applications

Ajouter dans `INSTALLED_APPS` :

```python
'django.contrib.sites',

'allauth',
'allauth.account',
'allauth.socialaccount',

'allauth.socialaccount.providers.google',
```

### Site ID

```python
SITE_ID = 1
```

### Authentication Backends

```python
AUTHENTICATION_BACKENDS = [
    'django.contrib.auth.backends.ModelBackend',
    'allauth.account.auth_backends.AuthenticationBackend',
]
```

### URLs

```python
path('accounts/', include('allauth.urls')),
```

---

## Utilisation

Dans un template Django :

```html
{% load socialaccount %}

<a href="{% provider_login_url 'google' %}">
    Continuer avec Google
</a>
```

---

## Profil utilisateur

Exemple :

```html
{% if user.is_authenticated %}
    <h2>Bienvenue {{ user.username }}</h2>
    <p>{{ user.email }}</p>
{% endif %}
```

---

## Déconnexion

```html
<a href="/accounts/logout/">
    Déconnexion
</a>
```

---

## Déploiement

En production :

### Ajouter le domaine

Authorized JavaScript Origins :

```text
https://monsite.com
```

Authorized Redirect URI :

```text
https://monsite.com/accounts/google/login/callback/
```

### Mettre à jour Django

```python
DEBUG = False

ALLOWED_HOSTS = [
    "monsite.com",
]
```

### Configurer HTTPS

Un certificat SSL est requis pour utiliser Google OAuth en production.

---

## Auteur

Développé avec Django et Google OAuth 2.0.
