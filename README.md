# Einfaches CRM - Abgabepaket für 5BHWI WS 2025

Dieses Paket enthält ein einfaches CRM (Flask) vorbereitet für Deployment auf **PythonAnywhere** mit **MySQL**.

## Inhalt des Pakets
- app.py — Flask-Anwendung
- models.py — SQLAlchemy Models
- seed_data.py — Seeder (erstellt Beispielnutzer, Kunden, Bestellungen, Kontakte)
- requirements.txt — Python-Abhängigkeiten
- config.py — Konfigurationsdatei (liest .env)
- .env.example — Beispiel für Umgebungsvariablen
- crm_dump.sql — SQL Dump (MySQL) mit Tabellen und minimalem Admin-Insert
- templates/ — HTML Templates (Bootstrap)
- README.md — diese Datei
- INSTALL_PYTHONANYWHERE.md — Schritt-für-Schritt Deployment-Anleitung
- SCREENSHOT_GUIDE.md — Welche Screenshots du abgeben sollst

## Quickstart lokal (Entwicklungszwecke)
1. Workspace erstellen:
   ```bash
   mkdir crm_app && cd crm_app
   # entpacke hier die Dateien aus dem ZIP
   python -m venv venv
   source venv/bin/activate   # Mac/Linux
   # oder: venv\Scripts\activate  # Windows
   pip install -r requirements.txt
   cp .env.example .env
   # Passe in .env die SQLALCHEMY_DATABASE_URI an oder nutze sqlite (default)
   ```

2. DB initialisieren & Testdaten:
   ```bash
   export FLASK_APP=app.py
   flask run  # oder python app.py
   # In einem anderen Terminal: python seed_data.py
   ```

3. Login:
   - admin / adminpass
   - teacher / teacherpass
   - employee / employee

## Hinweise
- Für die Abgabe nutze die MySQL-Datenbank auf PythonAnywhere; Anleitung siehe INSTALL_PYTHONANYWHERE.md
- Ändere das SECRET_KEY und sichere Passwörter bevor du öffentlich hostest.
