// Internationalization (i18n) Module
const translations = {
    en: {
        name: "English",
        flag: "🇬🇧",
        header: {
            title: "GoBD Invoicing Service",
            subtitle: "Professional German Tax-Compliant Invoice Generation"
        },
        nav: {
            invoices: "Invoices",
            clients: "Clients",
            profile: "Profile"
        },
        buttons: {
            newInvoice: "+ New Invoice",
            newClient: "+ New Client",
            delete: "Delete",
            cancel: "Cancel",
            confirm: "Confirm",
            save: "Save",
            create: "Create",
            download: "Download PDF",
            finalize: "Finalize & Generate PDF"
        },
        invoices: {
            title: "Invoices",
            noInvoices: "No invoices yet. Create your first invoice!",
            invoiceDate: "Invoice Date",
            serviceDate: "Service Date",
            netAmount: "Net Amount",
            tax: "Tax",
            total: "Total",
            draft: "Draft",
            finalized: "Finalized"
        },
        clients: {
            title: "Clients",
            noClients: "No clients yet. Create your first client!",
            companyName: "Company Name",
            address: "Address",
            email: "Email",
            contact: "Contact Person"
        },
        profile: {
            title: "Profile",
            name: "Business Name",
            address: "Address",
            taxNumber: "Tax Number",
            vatId: "VAT ID",
            bank: "Bank Name",
            iban: "IBAN",
            bic: "BIC"
        },
        notifications: {
            success: "Success!",
            error: "Error!",
            warning: "Warning!",
            wait: "Please wait, operation in progress...",
            invoiceCreated: "Invoice created successfully!",
            invoiceFinalized: "Invoice finalized successfully!",
            invoiceDeleted: "Invoice deleted successfully!",
            clientCreated: "Client created successfully!",
            clientDeleted: "Client deleted successfully!",
            profileSaved: "Profile saved successfully!"
        },
        confirmations: {
            deleteClient: "Delete Client",
            deleteClientMsg: "Are you sure you want to delete this client?",
            deleteInvoice: "Delete Invoice",
            deleteInvoiceMsg: "Are you sure you want to delete this invoice?",
            finalizeInvoice: "Finalize Invoice",
            finalizeInvoiceMsg: "Once finalized, the invoice cannot be modified.\n\nContinue?",
            deleteFinalizedWarning: "⚠️ WARNING: FINALIZED INVOICE",
            deleteFinalizedMsg: "⚠️ This is a FINALIZED invoice!\n\nDeleting finalized invoices violates GoBD compliance and may have legal consequences.\n\nAre you ABSOLUTELY SURE you want to delete this finalized invoice?"
        },
        cookie: {
            title: "Cookie Notice",
            message: "We use cookies to improve your experience. By using our service, you agree to our Cookie Policy.",
            accept: "Accept All",
            settings: "Settings",
            accepted: "Cookie preferences saved"
        },
        footer: {
            copyright: "© 2025 Freelance Developer. All rights reserved.",
            privacy: "Privacy Policy",
            terms: "Terms of Service",
            cookies: "Cookie Policy"
        }
    },
    uk: {
        name: "Українська",
        flag: "🇺🇦",
        header: {
            title: "GoBD Сервіс Рахунків",
            subtitle: "Професійна генерація рахунків згідно німецького податкового законодавства"
        },
        nav: {
            invoices: "Рахунки",
            clients: "Клієнти",
            profile: "Профіль"
        },
        buttons: {
            newInvoice: "+ Новий Рахунок",
            newClient: "+ Новий Клієнт",
            delete: "Видалити",
            cancel: "Скасувати",
            confirm: "Підтвердити",
            save: "Зберегти",
            create: "Створити",
            download: "Завантажити PDF",
            finalize: "Фіналізувати та Створити PDF"
        },
        invoices: {
            title: "Рахунки",
            noInvoices: "Рахунків ще немає. Створіть свій перший рахунок!",
            invoiceDate: "Дата Рахунку",
            serviceDate: "Дата Послуги",
            netAmount: "Сума без ПДВ",
            tax: "ПДВ",
            total: "Всього",
            draft: "Чернетка",
            finalized: "Фіналізовано"
        },
        clients: {
            title: "Клієнти",
            noClients: "Клієнтів ще немає. Створіть свого першого клієнта!",
            companyName: "Назва Компанії",
            address: "Адреса",
            email: "Email",
            contact: "Контактна Особа"
        },
        profile: {
            title: "Профіль",
            name: "Назва Бізнесу",
            address: "Адреса",
            taxNumber: "Податковий Номер",
            vatId: "ПДВ ID",
            bank: "Назва Банку",
            iban: "IBAN",
            bic: "BIC"
        },
        notifications: {
            success: "Успішно!",
            error: "Помилка!",
            warning: "Увага!",
            wait: "Зачекайте, операція виконується...",
            invoiceCreated: "Рахунок створено успішно!",
            invoiceFinalized: "Рахунок фіналізовано успішно!",
            invoiceDeleted: "Рахунок видалено успішно!",
            clientCreated: "Клієнта створено успішно!",
            clientDeleted: "Клієнта видалено успішно!",
            profileSaved: "Профіль збережено успішно!"
        },
        confirmations: {
            deleteClient: "Видалити Клієнта",
            deleteClientMsg: "Ви впевнені, що хочете видалити цього клієнта?",
            deleteInvoice: "Видалити Рахунок",
            deleteInvoiceMsg: "Ви впевнені, що хочете видалити цей рахунок?",
            finalizeInvoice: "Фіналізувати Рахунок",
            finalizeInvoiceMsg: "Після фіналізації рахунок не можна буде змінити.\n\nПродовжити?",
            deleteFinalizedWarning: "⚠️ УВАГА: ФІНАЛІЗОВАНИЙ РАХУНОК",
            deleteFinalizedMsg: "⚠️ Це ФІНАЛІЗОВАНИЙ рахунок!\n\nВидалення фіналізованих рахунків порушує вимоги GoBD і може мати юридичні наслідки.\n\nВи АБСОЛЮТНО ВПЕВНЕНІ, що хочете видалити цей рахунок?"
        },
        cookie: {
            title: "Повідомлення про Cookie",
            message: "Ми використовуємо cookies для покращення вашого досвіду. Користуючись нашим сервісом, ви погоджуєтесь з нашою Політикою Cookie.",
            accept: "Прийняти всі",
            settings: "Налаштування",
            accepted: "Налаштування cookie збережено"
        },
        footer: {
            copyright: "© 2025 Freelance Розробник. Всі права захищено.",
            privacy: "Політика Конфіденційності",
            terms: "Умови Використання",
            cookies: "Політика Cookie"
        }
    },
    de: {
        name: "Deutsch",
        flag: "🇩🇪",
        header: {
            title: "GoBD Rechnungsservice",
            subtitle: "Professionelle steuerrechtskonforme Rechnungserstellung"
        },
        nav: {
            invoices: "Rechnungen",
            clients: "Kunden",
            profile: "Profil"
        },
        buttons: {
            newInvoice: "+ Neue Rechnung",
            newClient: "+ Neuer Kunde",
            delete: "Löschen",
            cancel: "Abbrechen",
            confirm: "Bestätigen",
            save: "Speichern",
            create: "Erstellen",
            download: "PDF herunterladen",
            finalize: "Finalisieren & PDF erstellen"
        },
        invoices: {
            title: "Rechnungen",
            noInvoices: "Noch keine Rechnungen. Erstellen Sie Ihre erste Rechnung!",
            invoiceDate: "Rechnungsdatum",
            serviceDate: "Leistungsdatum",
            netAmount: "Nettobetrag",
            tax: "MwSt",
            total: "Gesamt",
            draft: "Entwurf",
            finalized: "Finalisiert"
        },
        clients: {
            title: "Kunden",
            noClients: "Noch keine Kunden. Erstellen Sie Ihren ersten Kunden!",
            companyName: "Firmenname",
            address: "Adresse",
            email: "E-Mail",
            contact: "Kontaktperson"
        },
        profile: {
            title: "Profil",
            name: "Firmenname",
            address: "Adresse",
            taxNumber: "Steuernummer",
            vatId: "USt-IdNr",
            bank: "Bankname",
            iban: "IBAN",
            bic: "BIC"
        },
        notifications: {
            success: "Erfolg!",
            error: "Fehler!",
            warning: "Warnung!",
            wait: "Bitte warten, Vorgang läuft...",
            invoiceCreated: "Rechnung erfolgreich erstellt!",
            invoiceFinalized: "Rechnung erfolgreich finalisiert!",
            invoiceDeleted: "Rechnung erfolgreich gelöscht!",
            clientCreated: "Kunde erfolgreich erstellt!",
            clientDeleted: "Kunde erfolgreich gelöscht!",
            profileSaved: "Profil erfolgreich gespeichert!"
        },
        confirmations: {
            deleteClient: "Kunde Löschen",
            deleteClientMsg: "Sind Sie sicher, dass Sie diesen Kunden löschen möchten?",
            deleteInvoice: "Rechnung Löschen",
            deleteInvoiceMsg: "Sind Sie sicher, dass Sie diese Rechnung löschen möchten?",
            finalizeInvoice: "Rechnung Finalisieren",
            finalizeInvoiceMsg: "Nach der Finalisierung kann die Rechnung nicht mehr geändert werden.\n\nFortfahren?",
            deleteFinalizedWarning: "⚠️ WARNUNG: FINALISIERTE RECHNUNG",
            deleteFinalizedMsg: "⚠️ Dies ist eine FINALISIERTE Rechnung!\n\nDas Löschen finalisierter Rechnungen verstößt gegen die GoBD und kann rechtliche Konsequenzen haben.\n\nSind Sie ABSOLUT SICHER, dass Sie diese Rechnung löschen möchten?"
        },
        cookie: {
            title: "Cookie-Hinweis",
            message: "Wir verwenden Cookies, um Ihre Erfahrung zu verbessern. Durch die Nutzung unseres Dienstes stimmen Sie unserer Cookie-Richtlinie zu.",
            accept: "Alle akzeptieren",
            settings: "Einstellungen",
            accepted: "Cookie-Einstellungen gespeichert"
        },
        footer: {
            copyright: "© 2025 Freelance Entwickler. Alle Rechte vorbehalten.",
            privacy: "Datenschutzerklärung",
            terms: "Nutzungsbedingungen",
            cookies: "Cookie-Richtlinie"
        }
    }
};

// Current language
let currentLang = localStorage.getItem('language') || 'en';

// Get translation
function t(path) {
    const keys = path.split('.');
    let value = translations[currentLang];
    
    for (const key of keys) {
        if (value && value[key] !== undefined) {
            value = value[key];
        } else {
            console.warn(`Translation not found: ${path}`);
            return path;
        }
    }
    
    return value;
}

// Set language
function setLanguage(lang) {
    if (!translations[lang]) {
        console.error(`Language not supported: ${lang}`);
        return;
    }
    
    currentLang = lang;
    localStorage.setItem('language', lang);
    updateUI();
    
    // Update active language button
    document.querySelectorAll('.lang-btn').forEach(btn => {
        btn.classList.remove('active');
        if (btn.dataset.lang === lang) {
            btn.classList.add('active');
        }
    });
}

// Update UI with current language
function updateUI() {
    // Update header
    document.querySelector('header h1').textContent = `📄 ${t('header.title')}`;
    document.querySelector('header .subtitle').textContent = t('header.subtitle');
    
    // Update tabs
    document.querySelectorAll('.tab-button').forEach((btn, index) => {
        const tabs = ['invoices', 'clients', 'profile'];
        btn.textContent = t(`nav.${tabs[index]}`);
    });
    
    // Update footer
    const footerCopyright = document.getElementById('footer-copyright');
    const linkPrivacy = document.getElementById('link-privacy');
    const linkTerms = document.getElementById('link-terms');
    const linkCookies = document.getElementById('link-cookies');
    
    if (footerCopyright) footerCopyright.textContent = t('footer.copyright');
    if (linkPrivacy) linkPrivacy.textContent = t('footer.privacy');
    if (linkTerms) linkTerms.textContent = t('footer.terms');
    if (linkCookies) linkCookies.textContent = t('footer.cookies');
    
    // Reload current tab content
    const activeTab = document.querySelector('.tab-content.active').id;
    if (activeTab === 'invoices-tab') {
        displayInvoices();
    } else if (activeTab === 'clients-tab') {
        displayClients();
    }
}

// Initialize language system
function initI18n() {
    // Set initial language
    setLanguage(currentLang);
    
    // Setup language buttons
    document.querySelectorAll('.lang-btn').forEach(btn => {
        btn.addEventListener('click', () => {
            setLanguage(btn.dataset.lang);
        });
    });
}
