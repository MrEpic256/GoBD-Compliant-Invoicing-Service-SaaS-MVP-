// API Base URL
const API_BASE = '/api';

// Global state
let currentUser = null;
let clients = [];
let invoices = [];
let itemCounter = 0;

// Custom Confirm Dialog
let confirmResolve = null;

function customConfirm(title, message) {
    return new Promise((resolve) => {
        confirmResolve = resolve;
        document.getElementById('confirm-title').textContent = title;
        document.getElementById('confirm-message').textContent = message;
        document.getElementById('confirm-modal').style.display = 'block';
    });
}

function closeConfirmModal(result) {
    document.getElementById('confirm-modal').style.display = 'none';
    if (confirmResolve) {
        confirmResolve(result);
        confirmResolve = null;
    }
}

// Close modal on background click
document.addEventListener('click', (e) => {
    const modal = document.getElementById('confirm-modal');
    if (e.target === modal) {
        closeConfirmModal(false);
    }
});

// Initialize app
document.addEventListener('DOMContentLoaded', () => {
    initTabs();
    initThemeSwitcher();
    initI18n();
    loadInitialData();
    setupForms();
    
    // Set today's date as default
    const today = new Date().toISOString().split('T')[0];
    document.getElementById('invoice-date').value = today;
    document.getElementById('service-date').value = today;
});

// Theme Switcher
function initThemeSwitcher() {
    const savedTheme = localStorage.getItem('theme') || 'purple';
    setTheme(savedTheme);
    
    document.querySelectorAll('.theme-btn').forEach(btn => {
        btn.addEventListener('click', () => {
            const theme = btn.dataset.theme;
            setTheme(theme);
            localStorage.setItem('theme', theme);
        });
    });
}

function setTheme(theme) {
    document.body.setAttribute('data-theme', theme);
    document.querySelectorAll('.theme-btn').forEach(btn => {
        btn.classList.remove('active');
        if (btn.dataset.theme === theme) {
            btn.classList.add('active');
        }
    });
}

// Tab Management
function initTabs() {
    const tabButtons = document.querySelectorAll('.tab-button');
    tabButtons.forEach(button => {
        button.addEventListener('click', () => {
            const tabName = button.dataset.tab;
            switchTab(tabName);
        });
    });
}

function switchTab(tabName) {
    // Update buttons
    document.querySelectorAll('.tab-button').forEach(btn => {
        btn.classList.remove('active');
    });
    document.querySelector(`[data-tab="${tabName}"]`).classList.add('active');
    
    // Update content
    document.querySelectorAll('.tab-content').forEach(content => {
        content.classList.remove('active');
    });
    document.getElementById(tabName).classList.add('active');
    
    // Reload data for the tab
    if (tabName === 'invoices') loadInvoices();
    if (tabName === 'clients') loadClients();
    if (tabName === 'profile') loadProfile();
}

// Load Initial Data
async function loadInitialData() {
    await loadProfile();
    await loadClients();
    await loadInvoices();
}

// API Calls
async function apiCall(endpoint, method = 'GET', data = null) {
    const options = {
        method,
        headers: {
            'Content-Type': 'application/json',
        },
    };
    
    if (data) {
        options.body = JSON.stringify(data);
    }
    
    const response = await fetch(`${API_BASE}${endpoint}`, options);
    
    if (!response.ok) {
        let errorMessage = 'API request failed';
        try {
            const error = await response.json();
            errorMessage = error.detail || errorMessage;
        } catch (jsonError) {
            // If response is not JSON, try to get text
            try {
                const text = await response.text();
                errorMessage = text || `HTTP Error ${response.status}`;
            } catch (textError) {
                errorMessage = `HTTP Error ${response.status}`;
            }
        }
        throw new Error(errorMessage);
    }
    
    // Handle 204 No Content (empty response)
    if (response.status === 204) {
        return null;
    }
    
    return response.json();
}

// Profile Management
let allProfiles = [];

async function loadProfiles() {
    try {
        allProfiles = await apiCall('/users/');
        updateProfileSelector();
        if (allProfiles.length > 0) {
            currentUser = allProfiles[0];
            displayProfile(currentUser);
        }
    } catch (error) {
        console.error('Error loading profiles:', error);
    }
}

function updateProfileSelector() {
    const selector = document.getElementById('profile-selector');
    selector.innerHTML = '<option value="">+ New Profile</option>';
    allProfiles.forEach(profile => {
        const option = document.createElement('option');
        option.value = profile.id;
        option.textContent = profile.profile_name;
        if (currentUser && currentUser.id === profile.id) {
            option.selected = true;
        }
        selector.appendChild(option);
    });
}

async function loadProfile() {
    await loadProfiles();
}

function displayProfile(user) {
    const deleteBtn = document.getElementById('delete-profile-btn');
    
    if (!user) {
        // Clear form for new profile
        document.getElementById('profile-profile-name').value = '';
        document.getElementById('profile-name').value = '';
        document.getElementById('profile-address').value = '';
        document.getElementById('profile-steuernummer').value = '';
        document.getElementById('profile-ustid').value = '';
        document.getElementById('profile-bank').value = '';
        document.getElementById('profile-iban').value = '';
        document.getElementById('profile-bic').value = '';
        // Hide delete button for new profile
        if (deleteBtn) deleteBtn.style.display = 'none';
        return;
    }
    
    document.getElementById('profile-profile-name').value = user.profile_name || '';
    document.getElementById('profile-name').value = user.name || '';
    document.getElementById('profile-address').value = user.address || '';
    document.getElementById('profile-steuernummer').value = user.steuernummer || '';
    document.getElementById('profile-ustid').value = user.ust_id_nr || '';
    document.getElementById('profile-bank').value = user.bank_name || '';
    document.getElementById('profile-iban').value = user.iban || user.bank_account || '';
    document.getElementById('profile-bic').value = user.bic || '';
    // Show delete button for existing profile
    if (deleteBtn) deleteBtn.style.display = 'block';
}

async function deleteProfile(force = false) {
    if (!currentUser) {
        showNotification('❌ No profile selected', 'error');
        return;
    }
    
    if (!force) {
        // First confirmation
        const confirmed1 = await customConfirm(
            'Delete Profile?',
            `Are you sure you want to delete profile "${currentUser.profile_name}"?`
        );
        if (!confirmed1) return;
        
        // Second confirmation
        const confirmed2 = await customConfirm(
            'FINAL WARNING',
            `This will permanently delete "${currentUser.profile_name}". Are you ABSOLUTELY sure?`
        );
        if (!confirmed2) return;
    }
    
    try {
        const endpoint = force ? `/users/${currentUser.id}?force=true` : `/users/${currentUser.id}`;
        await apiCall(endpoint, 'DELETE');
        showNotification('Profile deleted successfully', 'success');
        
        currentUser = null;
        await loadProfiles();
        displayProfile(null);
        
        const selector = document.getElementById('profile-selector');
        if (selector) selector.value = '';
        
    } catch (error) {
        console.error('Profile delete error:', error);
        
        if (error.message.includes('existing invoice')) {
            const match = error.message.match(/(\d+) existing invoice/);
            const count = match ? match[1] : 'some';
            
            const forceConfirmed = await customConfirm(
                'FORCE DELETE',
                `Profile has ${count} invoice(s). DELETE ALL INVOICES AND PROFILE?`
            );
            
            if (forceConfirmed) {
                await deleteProfile(true);
            }
        } else {
            showNotification('Error: ' + error.message, 'error');
        }
    }
}

// Client Management
async function loadClients() {
    try {
        clients = await apiCall('/clients/');
        displayClients();
        updateClientSelect();
    } catch (error) {
        console.error('Error loading clients:', error);
        document.getElementById('clients-list').innerHTML = '<p class="loading">Error loading clients</p>';
    }
}

function displayClients() {
    const container = document.getElementById('clients-list');
    
    if (clients.length === 0) {
        container.innerHTML = `<p class="loading">${t('clients.noClients')}</p>`;
        return;
    }
    
    container.innerHTML = clients.map(client => `
        <div class="card">
            <div class="card-header">
                <div>
                    <div class="card-title">${client.company_name}</div>
                    <div class="card-subtitle">${client.contact_person || ''}</div>
                </div>
            </div>
            <div class="card-body">
                <div class="card-info">
                    <div class="info-item">
                        <span class="info-label">Address</span>
                        <span class="info-value">${client.address}</span>
                    </div>
                    <div class="info-item">
                        <span class="info-label">Email</span>
                        <span class="info-value">${client.email || 'N/A'}</span>
                    </div>
                </div>
            </div>
            <div class="card-actions">
                <button class="btn btn-danger" onclick="deleteClient(${client.id})">🗑️ ${t('buttons.delete')}</button>
            </div>
        </div>
    `).join('');
}

function updateClientSelect() {
    const select = document.getElementById('client-select');
    select.innerHTML = '<option value="">Select Client</option>' + 
        clients.map(client => `<option value="${client.id}">${client.company_name}</option>`).join('');
}

let isDeletingClient = false;

async function deleteClient(clientId) {
    // Prevent double-click
    if (isDeletingClient) {
        showNotification(`⏳ ${t('notifications.wait')}`, 'warning');
        return;
    }
    
    const confirmed = await customConfirm(
        t('confirmations.deleteClient'),
        t('confirmations.deleteClientMsg')
    );
    if (!confirmed) return;
    
    isDeletingClient = true;
    
    try {
        await apiCall(`/clients/${clientId}`, 'DELETE');
        // Reload both list and select
        await loadClients();
        updateClientSelect();
        showNotification('✅ Client deleted successfully!', 'success');
    } catch (error) {
        // Better error messages
        let errorMsg = error.message;
        if (errorMsg.includes('not found')) {
            errorMsg = 'Client not found (already deleted?)';
        } else if (errorMsg.includes('existing invoices')) {
            errorMsg = 'Cannot delete client with existing invoices';
        }
        showNotification('❌ ' + errorMsg, 'error');
        // Reload list even on error to sync state
        await loadClients();
        updateClientSelect();
    } finally {
        isDeletingClient = false;
    }
}

// Invoice Management
async function loadInvoices() {
    try {
        invoices = await apiCall('/invoices/');
        displayInvoices();
    } catch (error) {
        console.error('Error loading invoices:', error);
        document.getElementById('invoices-list').innerHTML = '<p class="loading">Error loading invoices</p>';
    }
}

function displayInvoices() {
    const container = document.getElementById('invoices-list');
    
    if (invoices.length === 0) {
        container.innerHTML = `<p class="loading">${t('invoices.noInvoices')}</p>`;
        return;
    }
    
    container.innerHTML = invoices.map(invoice => {
        const client = invoice.client || { company_name: 'Unknown' };
        const statusBadge = invoice.is_finalized 
            ? `<span class="badge badge-finalized">${t('invoices.finalized')}</span>`
            : `<span class="badge badge-draft">${t('invoices.draft')}</span>`;
        
        return `
            <div class="card">
                <div class="card-header">
                    <div>
                        <div class="card-title">${invoice.invoice_number}</div>
                        <div class="card-subtitle">${client.company_name}</div>
                    </div>
                    ${statusBadge}
                </div>
                <div class="card-body">
                    <div class="card-info">
                        <div class="info-item">
                            <span class="info-label">Invoice Date</span>
                            <span class="info-value">${formatDate(invoice.invoice_date)}</span>
                        </div>
                        <div class="info-item">
                            <span class="info-label">Service Date</span>
                            <span class="info-value">${formatDate(invoice.service_date)}</span>
                        </div>
                        <div class="info-item">
                            <span class="info-label">Net Amount</span>
                            <span class="info-value">${formatCurrency(invoice.net_amount)}</span>
                        </div>
                        <div class="info-item">
                            <span class="info-label">Tax (${invoice.tax_rate}%)</span>
                            <span class="info-value">${formatCurrency(invoice.tax_amount)}</span>
                        </div>
                        <div class="info-item">
                            <span class="info-label">Total</span>
                            <span class="info-value"><strong>${formatCurrency(invoice.gross_amount)}</strong></span>
                        </div>
                    </div>
                </div>
                <div class="card-actions">
                    ${invoice.is_finalized 
                        ? `<button class="btn btn-success" onclick="downloadInvoice(${invoice.id})">📥 ${t('buttons.download')}</button>`
                        : `<button class="btn btn-primary" onclick="finalizeInvoice(${invoice.id})">✓ ${t('buttons.finalize')}</button>`
                    }
                    <button class="btn btn-danger" onclick="deleteInvoice(${invoice.id}, ${invoice.is_finalized})">🗑️ ${t('buttons.delete')}</button>
                </div>
            </div>
        `;
    }).join('');
}

async function finalizeInvoice(invoiceId) {
    const confirmed = await customConfirm(
        t('confirmations.finalizeInvoice'),
        t('confirmations.finalizeInvoiceMsg')
    );
    if (!confirmed) return;
    
    try {
        await apiCall(`/invoices/${invoiceId}/finalize`, 'POST');
        showNotification('✅ Invoice finalized successfully!', 'success');
        await loadInvoices();
    } catch (error) {
        showNotification('❌ Error finalizing invoice: ' + error.message, 'error');
    }
}

let isDeletingInvoice = false;

async function deleteInvoice(invoiceId, isFinalized) {
    // Prevent double-click
    if (isDeletingInvoice) {
        showNotification(`⏳ ${t('notifications.wait')}`, 'warning');
        return;
    }
    
    // First confirmation
    const confirmed1 = await customConfirm(
        t('confirmations.deleteInvoice'),
        t('confirmations.deleteInvoiceMsg')
    );
    if (!confirmed1) return;
    
    // Second confirmation for finalized invoices
    if (isFinalized) {
        const confirmed2 = await customConfirm(
            t('confirmations.deleteFinalizedWarning'),
            t('confirmations.deleteFinalizedMsg')
        );
        if (!confirmed2) return;
    }
    
    isDeletingInvoice = true;
    
    try {
        await apiCall(`/invoices/${invoiceId}?force=true`, 'DELETE');
        showNotification('✅ Invoice deleted successfully!', 'success');
        await loadInvoices();
    } catch (error) {
        // Better error messages
        let errorMsg = error.message;
        if (errorMsg.includes('not found')) {
            errorMsg = 'Invoice not found (already deleted?)';
        }
        showNotification('❌ ' + errorMsg, 'error');
        // Reload list even on error
        await loadInvoices();
    } finally {
        isDeletingInvoice = false;
    }
}

function downloadInvoice(invoiceId) {
    showNotification('📄 Завантаження PDF...', 'success');
    
    // Create download link
    const downloadUrl = `${API_BASE}/invoices/${invoiceId}/download`;
    const link = document.createElement('a');
    link.href = downloadUrl;
    link.download = `invoice_${invoiceId}.pdf`;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    
    setTimeout(() => {
        showNotification('✅ PDF завантажено успішно!', 'success');
    }, 500);
}

// Invoice Items Management
function addInvoiceItem() {
    itemCounter++;
    const container = document.getElementById('invoice-items');
    const itemDiv = document.createElement('div');
    itemDiv.className = 'invoice-item';
    itemDiv.id = `item-${itemCounter}`;
    
    itemDiv.innerHTML = `
        <div class="item-header">
            <h4>Item ${itemCounter}</h4>
            <button type="button" class="remove-item" onclick="removeInvoiceItem('item-${itemCounter}')">Remove</button>
        </div>
        <div class="form-group">
            <label>Description *</label>
            <input type="text" class="item-description" required>
        </div>
        <div class="form-row">
            <div class="form-group">
                <label>Quantity *</label>
                <input type="number" class="item-quantity" step="0.01" min="0" value="1" required>
            </div>
            <div class="form-group">
                <label>Unit Price (€) *</label>
                <input type="number" class="item-price" step="0.01" min="0" required>
            </div>
        </div>
    `;
    
    container.appendChild(itemDiv);
}

function removeInvoiceItem(itemId) {
    document.getElementById(itemId).remove();
}

// Modal Management
function updateInvoiceProfileSelect() {
    const select = document.getElementById('invoice-profile-select');
    select.innerHTML = '<option value="">Select Profile</option>';
    allProfiles.forEach(profile => {
        const option = document.createElement('option');
        option.value = profile.id;
        option.textContent = profile.profile_name;
        select.appendChild(option);
    });
    // Pre-select current profile if set
    if (currentUser) {
        select.value = currentUser.id;
    }
}

function showCreateInvoiceForm() {
    if (allProfiles.length === 0) {
        showNotification('⚠️ Please create your profile first!', 'warning');
        setTimeout(() => switchTab('profile'), 500);
        return;
    }
    
    if (clients.length === 0) {
        showNotification('⚠️ Please create a client first!', 'warning');
        setTimeout(() => switchTab('clients'), 500);
        return;
    }
    
    document.getElementById('invoice-form').reset();
    document.getElementById('invoice-items').innerHTML = '';
    itemCounter = 0;
    addInvoiceItem();
    
    const today = new Date().toISOString().split('T')[0];
    document.getElementById('invoice-date').value = today;
    document.getElementById('service-date').value = today;
    
    // Populate profile selector
    updateInvoiceProfileSelect();
    
    document.getElementById('invoice-modal').style.display = 'block';
}

// Notification System
function showNotification(message, type = 'info') {
    // Remove existing notification
    const existing = document.querySelector('.notification');
    if (existing) {
        existing.remove();
    }
    
    // Create notification
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.textContent = message;
    document.body.appendChild(notification);
    
    // Trigger animation
    setTimeout(() => notification.classList.add('show'), 10);
    
    // Auto remove after 3 seconds
    setTimeout(() => {
        notification.classList.remove('show');
        setTimeout(() => notification.remove(), 300);
    }, 3000);
}

function closeInvoiceModal() {
    document.getElementById('invoice-modal').style.display = 'none';
}

function showCreateClientForm() {
    document.getElementById('client-form').reset();
    document.getElementById('client-modal').style.display = 'block';
}

function closeClientModal() {
    document.getElementById('client-modal').style.display = 'none';
}

// Form Submissions
function setupForms() {
    // Profile Form
    document.getElementById('profile-form').addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const profileData = {
            profile_name: document.getElementById('profile-profile-name').value,
            name: document.getElementById('profile-name').value,
            address: document.getElementById('profile-address').value,
            steuernummer: document.getElementById('profile-steuernummer').value,
            ust_id_nr: document.getElementById('profile-ustid').value,
            bank_name: document.getElementById('profile-bank').value,
            bank_account: document.getElementById('profile-iban').value,
            iban: document.getElementById('profile-iban').value,
            bic: document.getElementById('profile-bic').value,
        };
        
        try {
            if (currentUser) {
                // Update existing profile
                currentUser = await apiCall(`/users/${currentUser.id}`, 'PUT', profileData);
                showNotification('✅ Profile updated successfully!', 'success');
            } else {
                // Create new profile
                currentUser = await apiCall('/users/', 'POST', profileData);
                showNotification('✅ Profile created successfully!', 'success');
            }
            displayProfile(currentUser);
            await loadProfiles(); // Reload profiles list
        } catch (error) {
            console.error('Profile save error:', error);
            let errorMsg = error.message;
            if (error.message.includes('422')) {
                errorMsg = 'Validation error. Please check: Profile Name must be unique, Name and Address are required.';
            } else if (error.message.includes('profile_name')) {
                errorMsg = 'Profile name already exists. Please choose a different name.';
            }
            showNotification('❌ ' + errorMsg, 'error');
        }
    });
    
    // Profile Selector
    document.getElementById('profile-selector').addEventListener('change', (e) => {
        const profileId = e.target.value;
        if (profileId === '') {
            // New profile
            currentUser = null;
            displayProfile(null);
        } else {
            // Select existing profile
            currentUser = allProfiles.find(p => p.id == profileId);
            displayProfile(currentUser);
        }
    });
    
    // Client Form
    document.getElementById('client-form').addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const clientData = {
            company_name: document.getElementById('client-company').value,
            address: document.getElementById('client-address').value,
            contact_person: document.getElementById('client-contact').value,
            email: document.getElementById('client-email').value,
        };
        
        try {
            await apiCall('/clients/', 'POST', clientData);
            closeClientModal();
            await loadClients();
            showNotification('✅ Client created successfully!', 'success');
        } catch (error) {
            showNotification('❌ Error creating client: ' + error.message, 'error');
        }
    });
    
    // Invoice Form
    document.getElementById('invoice-form').addEventListener('submit', async (e) => {
        e.preventDefault();
        
        // Collect items
        const itemElements = document.querySelectorAll('.invoice-item');
        const items = Array.from(itemElements).map((elem, index) => ({
            description: elem.querySelector('.item-description').value,
            quantity: parseFloat(elem.querySelector('.item-quantity').value),
            unit_price: parseFloat(elem.querySelector('.item-price').value),
            position: index + 1
        }));
        
        const pdfFilename = document.getElementById('pdf-filename').value.trim();
        const selectedProfileId = parseInt(document.getElementById('invoice-profile-select').value);
        
        if (!selectedProfileId) {
            showNotification('❌ Please select a profile', 'error');
            return;
        }
        
        const invoiceData = {
            user_id: selectedProfileId,  // Which profile is issuing this invoice
            client_id: parseInt(document.getElementById('client-select').value),
            invoice_date: document.getElementById('invoice-date').value + 'T00:00:00',
            service_date: document.getElementById('service-date').value + 'T00:00:00',
            tax_rate: parseFloat(document.getElementById('tax-rate').value),
            pdf_filename: pdfFilename || null,
            items: items
        };
        
        try {
            await apiCall('/invoices/', 'POST', invoiceData);
            closeInvoiceModal();
            await loadInvoices();
            showNotification('✅ Invoice created successfully!', 'success');
        } catch (error) {
            showNotification('❌ Error creating invoice: ' + error.message, 'error');
        }
    });
}

// Utility Functions
function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('de-DE');
}

function formatCurrency(amount) {
    return new Intl.NumberFormat('de-DE', {
        style: 'currency',
        currency: 'EUR'
    }).format(amount);
}

// Close modals when clicking outside
window.onclick = function(event) {
    const invoiceModal = document.getElementById('invoice-modal');
    const clientModal = document.getElementById('client-modal');
    
    if (event.target === invoiceModal) {
        closeInvoiceModal();
    }
    if (event.target === clientModal) {
        closeClientModal();
    }
}
