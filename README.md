# 🧾 GoBD-Compliant Invoicing Service

[🇬🇧 English](#english) | [🇩🇪 Deutsch](#deutsch)

---

## 🇬🇧 English {#english}

### Professional Invoice Management System for German Market

A modern, tax-compliant invoicing solution designed for freelancers and small businesses operating in Germany. Built with GoBD (Grundsätze zur ordnungsmäßigen Führung und Aufbewahrung von Büchern) compliance at its core.

---

## ✨ Key Features

### 📊 Core Functionality
- **GoBD-Compliant**: Sequential invoice numbering (INV-2025-0001, INV-2025-0002, etc.)
- **Multi-Profile System**: Manage multiple businesses/brands from one account
- **Professional PDF Generation**: Automatic creation of tax-compliant invoice PDFs
- **Client Management**: Store and organize customer information
- **Tax Calculation**: Automatic VAT calculation (19% default, customizable)
- **Multi-Language**: English, Ukrainian, and German interface

### 🎨 Design & UX
- **5 Premium Themes**: Purple Dream, Ocean Wave, Sunset Glow, Light Mode, Dark Mode
- **3D Animated Background**: Modern, eye-catching interface
- **Responsive Design**: Works on desktop and tablets
- **Intuitive Navigation**: Tab-based interface for easy access

### 🔐 Data Management
- **Profile System**: Create and manage multiple business profiles
- **Safe Deletion**: Double confirmation for critical actions
- **Force Delete**: Option to delete profiles with all associated data
- **Database Tools**: Easy cleanup and management utilities

---

## 📸 Screenshots

### Invoices Management

![Invoices](Rechnungen.png)

*Create, finalize, and download professional invoices*

### Client Management

![Clients](Kunden.png)

*Organize and manage your customer database*

### Profile Management

![Profile](Profil.png)

*Manage multiple business profiles with complete information*

---

## 🚀 Quick Start

### Prerequisites

```bash
Python 3.8 or higher
pip (Python package manager)
```

### Installation

1. **Clone the repository**

```bash
git clone https://github.com/yourusername/gobd-invoicing.git
cd "GoBD-Compliant Invoicing Service (SaaS MVP)"
```

2. **Install dependencies**

```bash
pip install -r requirements.txt
```

3. **Run the application**

```bash
python run.py
```

4. **Open your browser**

```
http://localhost:8080
```

---

## 📖 User Guide

### Step 1: Create Your Business Profile

1. Navigate to **"Profil"** tab
2. Click **"+ New Profile"** in the dropdown
3. Fill in required fields:
   - **Profile Name**: Unique identifier (e.g., "My Freelance Business")
   - **Name/Company**: Your business name
   - **Address**: Your business address
4. Optional fields:
   - Tax number (Steuernummer)
   - VAT ID (USt-IdNr)
   - Bank details (IBAN, BIC, Bank Name)
5. Click **"Save Profile"**

### Step 2: Add Clients

1. Go to **"Kunden"** (Clients) tab
2. Click **"+ New Client"**
3. Enter client information:
   - Name/Company
   - Address
   - Optional: Tax number, contact details
4. Click **"Create Client"**

### Step 3: Create an Invoice

1. Go to **"Rechnungen"** (Invoices) tab
2. Click **"+ New Invoice"**
3. Select:
   - **Profile**: Which business is issuing the invoice
   - **Client**: Who receives the invoice
   - **Invoice Date**: Date of invoice creation
   - **Service Date**: Date of service/delivery
   - **Tax Rate**: Default 19% (adjustable)
4. Add line items:
   - Description
   - Quantity
   - Unit Price
5. Optional: Set custom PDF filename
6. Click **"Create Invoice"**
7. Click **"✓ Finalize & Generate PDF"** to lock the invoice
8. Click **"📥 Download PDF"** to save

---

## 🎨 Customization

### Theme Selection

Click the theme icon (🎨) in the header to choose from:

- 🌙 **Purple Dream**: Modern purple gradient
- 🌊 **Ocean Wave**: Calm blue tones
- 🌅 **Sunset Glow**: Warm orange gradient
- ☀️ **Light Mode**: Clean white interface
- 🌑 **Dark Mode**: Easy on the eyes

### Language Options

Click the language selector to switch between:

- 🇬🇧 **English (EN)**
- 🇺🇦 **Ukrainian (UA)**
- 🇩🇪 **German (DE)**

---

## 🗑️ Profile Management

### Deleting a Profile

**Warning**: This action is permanent!

1. Select the profile you want to delete
2. Click **"🗑️ Delete Profile"** button
3. **First Confirmation**: Confirm you want to delete
4. **Second Confirmation**: Final warning
5. If profile has invoices:
   - **Third Confirmation**: Force Delete option
   - This will delete ALL invoices and the profile
6. Profile and all data removed

---

## 🛠️ Technology Stack

| Component | Technology |
|-----------|------------|
| Backend Framework | FastAPI (Python) |
| Database | SQLite |
| ORM | SQLAlchemy |
| PDF Generation | WeasyPrint |
| Frontend | HTML5, CSS3, Vanilla JavaScript |
| API Documentation | OpenAPI (Swagger) |

---

## 📁 Project Structure

```
.
├── app/
│   ├── main.py          # FastAPI routes and endpoints
│   ├── models.py        # SQLAlchemy database models
│   ├── schemas.py       # Pydantic data validation schemas
│   ├── crud.py          # Database operations
│   ├── database.py      # Database configuration
│   └── pdf_generator.py # Invoice PDF generation
├── static/
│   ├── index.html       # Main application interface
│   ├── app.js          # Frontend JavaScript logic
│   ├── styles.css      # Application styling
│   └── *.png           # Screenshots and images
├── run.py              # Application entry point
├── requirements.txt    # Python dependencies
├── clean_database.py   # Database cleanup utility
└── README.md          # This file
```

---

## 📄 GoBD Compliance

This system is designed to meet German **GoBD** requirements:

✅ **Sequential Numbering**: Invoices numbered in order (INV-2025-0001, 0002, etc.)  
✅ **Immutability**: Finalized invoices cannot be edited  
✅ **Complete Records**: All required fields (sender, recipient, items, tax, dates)  
✅ **Audit Trail**: Complete history of all actions  
✅ **Permanent Storage**: PDF archiving for legal compliance  
✅ **Data Integrity**: Timestamped records with referential integrity  

**Important**: Always consult with a tax professional to ensure compliance with current regulations.

---

## 🔧 Database Management

### Clean Database

Remove all data and start fresh:

```bash
python clean_database.py
```

**Warning**: This deletes ALL users, clients, and invoices. Use with caution!

---

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the **MIT License** - see the LICENSE file for details.

---

## 👨‍💻 Developer

Developed with ❤️ by a Freelance Developer

---

## 🆘 Support

For issues, questions, or feature requests:
- Open an issue on GitHub
- Contact: [your-email@example.com]

---

## 🇩🇪 Deutsch {#deutsch}

### Professionelles Rechnungsverwaltungssystem für den deutschen Markt

Eine moderne, steuerrechtskonforme Rechnungslösung für Freiberufler und kleine Unternehmen in Deutschland. Mit GoBD (Grundsätze zur ordnungsmäßigen Führung und Aufbewahrung von Büchern) Konformität im Kern entwickelt.

---

## ✨ Hauptfunktionen

### 📊 Kernfunktionalität

- **GoBD-konform**: Fortlaufende Rechnungsnummerierung (INV-2025-0001, INV-2025-0002, etc.)
- **Multi-Profil-System**: Verwaltung mehrerer Unternehmen/Marken von einem Konto aus
- **Professionelle PDF-Erstellung**: Automatische Erstellung steuerkonformer Rechnungs-PDFs
- **Kundenverwaltung**: Speicherung und Organisation von Kundeninformationen
- **Steuerberechnung**: Automatische MwSt-Berechnung (19% Standard, anpassbar)
- **Mehrsprachig**: Englische, ukrainische und deutsche Benutzeroberfläche

### 🎨 Design & UX

- **5 Premium-Themes**: Purple Dream, Ocean Wave, Sunset Glow, Light Mode, Dark Mode
- **3D-animierter Hintergrund**: Moderne, ansprechende Benutzeroberfläche
- **Responsives Design**: Funktioniert auf Desktop und Tablets
- **Intuitive Navigation**: Tab-basierte Oberfläche für einfachen Zugriff

### 🔐 Datenverwaltung

- **Profilsystem**: Erstellen und Verwalten mehrerer Unternehmensprofile
- **Sichere Löschung**: Doppelte Bestätigung für kritische Aktionen
- **Erzwungenes Löschen**: Option zum Löschen von Profilen mit allen zugehörigen Daten
- **Datenbank-Tools**: Einfache Bereinigungs- und Verwaltungshilfsmittel

---

## 📸 Screenshots

### Rechnungsverwaltung

![Rechnungen](Rechnungen.png)

*Erstellen, finalisieren und herunterladen professioneller Rechnungen*

### Kundenverwaltung

![Kunden](Kunden.png)

*Organisieren und verwalten Sie Ihre Kundendatenbank*

### Profilverwaltung

![Profil](Profil.png)

*Verwalten Sie mehrere Unternehmensprofile mit vollständigen Informationen*

---

## 🚀 Schnellstart

### Voraussetzungen

```bash
Python 3.8 oder höher
pip (Python-Paketmanager)
```

### Installation

1. **Repository klonen**

```bash
git clone https://github.com/yourusername/gobd-invoicing.git
cd "GoBD-Compliant Invoicing Service (SaaS MVP)"
```

2. **Abhängigkeiten installieren**

```bash
pip install -r requirements.txt
```

3. **Anwendung starten**

```bash
python run.py
```

4. **Browser öffnen**

```
http://localhost:8080
```

---

## 📖 Benutzerhandbuch

### Schritt 1: Unternehmensprofil erstellen

1. Navigieren Sie zur Registerkarte **"Profil"**
2. Klicken Sie auf **"+ New Profile"** im Dropdown-Menü
3. Pflichtfelder ausfüllen:
   - **Profilname**: Eindeutige Kennung (z.B. "Mein Freelance-Business")
   - **Name/Firma**: Ihr Unternehmensname
   - **Adresse**: Ihre Geschäftsadresse
4. Optionale Felder:
   - Steuernummer
   - USt-IdNr
   - Bankverbindung (IBAN, BIC, Bankname)
5. Klicken Sie auf **"Save Profile"**

### Schritt 2: Kunden hinzufügen

1. Gehen Sie zur Registerkarte **"Kunden"**
2. Klicken Sie auf **"+ New Client"**
3. Kundeninformationen eingeben:
   - Name/Firma
   - Adresse
   - Optional: Steuernummer, Kontaktdaten
4. Klicken Sie auf **"Create Client"**

### Schritt 3: Rechnung erstellen

1. Gehen Sie zur Registerkarte **"Rechnungen"**
2. Klicken Sie auf **"+ New Invoice"**
3. Auswählen:
   - **Profil**: Welches Unternehmen stellt die Rechnung aus
   - **Kunde**: Wer erhält die Rechnung
   - **Rechnungsdatum**: Datum der Rechnungserstellung
   - **Leistungsdatum**: Datum der Leistung/Lieferung
   - **Steuersatz**: Standard 19% (anpassbar)
4. Positionen hinzufügen:
   - Beschreibung
   - Menge
   - Einzelpreis
5. Optional: Benutzerdefinierten PDF-Dateinamen festlegen
6. Klicken Sie auf **"Create Invoice"**
7. Klicken Sie auf **"✓ Finalize & Generate PDF"** um die Rechnung zu sperren
8. Klicken Sie auf **"📥 Download PDF"** zum Speichern

---

## 🎨 Anpassung

### Theme-Auswahl

Klicken Sie auf das Theme-Symbol (🎨) im Header, um zu wählen aus:

- 🌙 **Purple Dream**: Moderner lila Farbverlauf
- 🌊 **Ocean Wave**: Ruhige Blautöne
- 🌅 **Sunset Glow**: Warmer oranger Farbverlauf
- ☀️ **Light Mode**: Saubere weiße Oberfläche
- 🌑 **Dark Mode**: Augenschonend

### Sprachoptionen

Klicken Sie auf den Sprachselektor, um zu wechseln zwischen:

- 🇬🇧 **Englisch (EN)**
- 🇺🇦 **Ukrainisch (UA)**
- 🇩🇪 **Deutsch (DE)**

---

## 🗑️ Profilverwaltung

### Profil löschen

**Warnung**: Diese Aktion ist dauerhaft!

1. Wählen Sie das zu löschende Profil aus
2. Klicken Sie auf **"🗑️ Delete Profile"**
3. **Erste Bestätigung**: Löschung bestätigen
4. **Zweite Bestätigung**: Letzte Warnung
5. Wenn Profil Rechnungen hat:
   - **Dritte Bestätigung**: Force Delete Option
   - Dies löscht ALLE Rechnungen und das Profil
6. Profil und alle Daten werden entfernt

---

## 🛠️ Technologie-Stack

| Komponente | Technologie |
|-----------|------------|
| Backend Framework | FastAPI (Python) |
| Datenbank | SQLite |
| ORM | SQLAlchemy |
| PDF-Generierung | WeasyPrint |
| Frontend | HTML5, CSS3, Vanilla JavaScript |
| API-Dokumentation | OpenAPI (Swagger) |

---

## 📁 Projektstruktur

```
.
├── app/
│   ├── main.py          # FastAPI Routes und Endpoints
│   ├── models.py        # SQLAlchemy Datenbankmodelle
│   ├── schemas.py       # Pydantic Validierungsschemas
│   ├── crud.py          # Datenbankoperationen
│   ├── database.py      # Datenbankkonfiguration
│   └── pdf_generator.py # Rechnungs-PDF-Generierung
├── static/
│   ├── index.html       # Hauptanwendungsoberfläche
│   ├── app.js          # Frontend JavaScript Logik
│   ├── styles.css      # Anwendungsstyling
│   └── *.png           # Screenshots und Bilder
├── run.py              # Anwendungseinstiegspunkt
├── requirements.txt    # Python-Abhängigkeiten
├── clean_database.py   # Datenbank-Bereinigungstool
└── README.md          # Diese Datei
```

---

## 📄 GoBD-Konformität

Dieses System erfüllt die deutschen **GoBD**-Anforderungen:

✅ **Fortlaufende Nummerierung**: Rechnungen in Reihenfolge nummeriert  
✅ **Unveränderlichkeit**: Finalisierte Rechnungen können nicht bearbeitet werden  
✅ **Vollständige Aufzeichnungen**: Alle erforderlichen Felder vorhanden  
✅ **Prüfpfad**: Vollständige Historie aller Aktionen  
✅ **Dauerhafte Speicherung**: PDF-Archivierung für rechtliche Konformität  
✅ **Datenintegrität**: Zeitgestempelte Datensätze mit referenzieller Integrität  

**Wichtig**: Konsultieren Sie immer einen Steuerberater, um die Einhaltung aktueller Vorschriften sicherzustellen.

---

## 🔧 Datenbankverwaltung

### Datenbank bereinigen

Alle Daten entfernen und neu beginnen:

```bash
python clean_database.py
```

**Warnung**: Dies löscht ALLE Benutzer, Kunden und Rechnungen. Mit Vorsicht verwenden!

---

## 🤝 Beiträge

Beiträge sind willkommen! Bitte:

1. Repository forken
2. Feature-Branch erstellen (`git checkout -b feature/AmazingFeature`)
3. Änderungen committen (`git commit -m 'Add some AmazingFeature'`)
4. Zum Branch pushen (`git push origin feature/AmazingFeature`)
5. Pull Request öffnen

---

## 📝 Lizenz

Dieses Projekt ist unter der **MIT-Lizenz** lizenziert - siehe LICENSE-Datei für Details.

---

## 👨‍💻 Entwickler

Mit ❤️ entwickelt von einem Freelance-Entwickler

---

## 🆘 Support

Für Probleme, Fragen oder Feature-Anfragen:
- Öffnen Sie ein Issue auf GitHub
- Kontakt: [your-email@example.com]

---

**Made in Germany 🇩🇪 | Built for Compliance ✅ | Designed for Simplicity 🎨**
