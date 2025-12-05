# Deployment-Anleitung: PythonAnywhere + MySQL (Schritt-für-Schritt)

Datum: 03.12.2025

Diese Anleitung führt dich durch das Deployment des CRM auf PythonAnywhere mit einer MySQL-Datenbank.

## 1) Account & Web App anlegen
1. Registriere dich auf https://www.pythonanywhere.com und logge dich ein.
2. Gehe zu **Databases** -> MySQL -> Erstelle eine neue Datenbank (z. B. crm_db).
   - Notiere Nutzername (dein PA username) und Passwort.

## 2) Upload des Projekts
1. Auf PythonAnywhere: öffne **Files**.
2. Lade die ZIP hoch (die Datei, die du von uns bekommen hast) und entpacke sie im Home-Verzeichnis, z.B. `/home/yourusername/crm_app/`.

## 3) Virtuelle Umgebung & Dependencies
1. Öffne die **Bash**-Konsole (Consoles -> Start a new console -> Bash).
2. Erstelle ein venv (empfohlen Python 3.11+):
   ```bash
   python3.11 -m venv ~/venv-crm
   source ~/venv-crm/bin/activate
   cd ~/crm_app
   pip install -r requirements.txt
   ```
   **Wichtig:** pip installiert alle Pakete; falls Fehler bei Flask-Migrate oder pymysql, prüfe die Python-Version.

## 4) Umgebungsvariablen (.env)
1. Öffne `.env.example`, kopiere als `.env` und passe `SQLALCHEMY_DATABASE_URI` an:
   Beispiel (PythonAnywhere MySQL):
   ```
   SQLALCHEMY_DATABASE_URI=mysql+pymysql://<username>:<password>@<username>.mysql.pythonanywhere-services.com/<username>$crm_db
   SECRET_KEY=change-me
   FLASK_APP=app.py
   FLASK_ENV=production
   ```
2. Speichere `.env`.

## 5) Datenbank initialisieren
Du kannst entweder die SQL-Dump-Datei importieren (empfohlen für Abgabe) ODER die Flask-Modelle verwenden.

### Variante A: SQL-Dump importieren (empfohlen)
1. Lade die Datei `crm_dump.sql` auf PythonAnywhere hoch (Files).
2. In der Bash:
   ```bash
   mysql --user=<username> --password
   -- Falls mysql client nicht verfügbar, benutze die PythonAnywhere DB-Import GUI:
   ```

### Variante B: Mit Flask-Seed (einfach)
1. In Bash:
   ```bash
   source ~/venv-crm/bin/activate
   cd ~/crm_app
   python seed_data.py
   ```
   Dadurch werden Tabellen erzeugt und Beispiel-Daten angelegt.

## 6) Web App konfigurieren
1. Gehe zu **Web** -> Add a new web app -> Wähle manual configuration -> Python 3.11.
2. Setze **Working directory** auf `/home/<username>/crm_app`.
3. Setze **Virtualenv** Pfad zu `~/venv-crm`.
4. Wähle WSGI configuration file und editiere wie folgt:
   ```python
   import sys
   path = '/home/<username>/crm_app'
   if path not in sys.path:
       sys.path.insert(0, path)

   from app import create_app
   application = create_app()
   ```
5. Reload the web app.

## 7) Teste die Anwendung
Öffne deine Web-URL `https://<username>.pythonanywhere.com/` und logge dich mit `admin/adminpass`.

## Troubleshooting (häufige Fehler)
- "ModuleNotFoundError": Stelle sicher, dass dein virtualenv aktiv ist und requirements installiert sind.
- "Access denied" bei MySQL: Überprüfe Nutzer/DB Namen.
- "Can't locate requirements.txt": Du bist evtl. im falschen Verzeichnis.
