# Kahuta Knights Armwrestling Championship - Registration Site

A Flask web app recreating the Zarrar Armwrestling registration form, re-themed
with the Kahuta Knights logo and background.

## File structure
```
zarrar_armwrestling/
├── app.py                  # Flask application (routes, form handling, CSV storage)
├── requirements.txt        # Python dependencies
├── registrations.csv       # Created automatically on first submission
├── templates/
│   └── index.html          # Registration form page (Jinja2 template)
└── static/
    ├── css/
    │   └── style.css       # Gold/black Kahuta Knights theme
    ├── images/
    │   ├── logo.jpg        # Kahuta Knights logo (shown at top of form)
    │   └── bg.png           # Knight background image
    └── uploads/             # Uploaded fee-payment screenshots land here
```

## How it works
- `GET /` renders the registration form (`templates/index.html`).
- `POST /submit` (in `app.py`) validates required fields (Phone, Email,
  Screenshot), saves the uploaded screenshot into `static/uploads/` with a
  timestamped filename, and appends a row to `registrations.csv`.
- Flash messages show success/error feedback back on the form page.

## Run it locally
```bash
cd zarrar_armwrestling
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Then open http://127.0.0.1:5000 in your browser.

## Customize
- Replace `static/images/logo.jpg` / `bg.png` with higher-res versions any time.
- Edit account details / contact number directly in `templates/index.html`.
- Registrations are stored in `registrations.csv` — open it in Excel to review
  entries, or swap in a real database later if you need more than a simple file.
