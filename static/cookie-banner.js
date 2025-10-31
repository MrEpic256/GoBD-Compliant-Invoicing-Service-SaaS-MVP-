// Cookie Banner & GDPR Compliance
(function() {
    'use strict';
    
    const COOKIE_CONSENT_KEY = 'cookie_consent';
    const COOKIE_CONSENT_EXPIRE_DAYS = 365;
    
    // Check if user already gave consent
    function hasConsent() {
        return localStorage.getItem(COOKIE_CONSENT_KEY) === 'true';
    }
    
    // Save consent
    function saveConsent() {
        localStorage.setItem(COOKIE_CONSENT_KEY, 'true');
        const expiryDate = new Date();
        expiryDate.setDate(expiryDate.getDate() + COOKIE_CONSENT_EXPIRE_DAYS);
        localStorage.setItem(COOKIE_CONSENT_KEY + '_expiry', expiryDate.toISOString());
    }
    
    // Create cookie banner
    function createBanner() {
        const banner = document.createElement('div');
        banner.id = 'cookie-banner';
        banner.className = 'cookie-banner';
        
        banner.innerHTML = `
            <div class="cookie-banner-content">
                <div class="cookie-banner-text">
                    <h3>🍪 ${t('cookie.title')}</h3>
                    <p>${t('cookie.message')}</p>
                </div>
                <div class="cookie-banner-actions">
                    <button class="btn btn-secondary" id="cookie-settings">${t('cookie.settings')}</button>
                    <button class="btn btn-primary" id="cookie-accept">${t('cookie.accept')}</button>
                </div>
            </div>
        `;
        
        document.body.appendChild(banner);
        
        // Event listeners
        document.getElementById('cookie-accept').addEventListener('click', acceptCookies);
        document.getElementById('cookie-settings').addEventListener('click', showSettings);
        
        // Show banner with animation
        setTimeout(() => banner.classList.add('show'), 100);
    }
    
    // Accept cookies
    function acceptCookies() {
        saveConsent();
        const banner = document.getElementById('cookie-banner');
        banner.classList.remove('show');
        setTimeout(() => banner.remove(), 300);
        showNotification('✅ ' + t('cookie.accepted'), 'success');
    }
    
    // Show settings (for now just accept)
    function showSettings() {
        acceptCookies();
    }
    
    // Initialize
    function init() {
        if (!hasConsent()) {
            // Wait for DOM to be ready
            if (document.readyState === 'loading') {
                document.addEventListener('DOMContentLoaded', createBanner);
            } else {
                createBanner();
            }
        }
    }
    
    // Start
    init();
})();
