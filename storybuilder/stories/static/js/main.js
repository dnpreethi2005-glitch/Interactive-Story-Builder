/* ============================================
   INTERACTIVE STORY BUILDER - MAIN JAVASCRIPT
   ============================================ */

document.addEventListener('DOMContentLoaded', function() {
    console.log('Story Builder initialized');
    initializeCardAnimations();
    initializeFormValidation();
    initializeTooltips();
    initializeVoting();
});

/* ============================================
   CARD ANIMATIONS
   ============================================ */

function initializeCardAnimations() {
    const cards = document.querySelectorAll('.transition-card, .card');
    
    cards.forEach((card, index) => {
        card.style.opacity = '0';
        card.style.animation = `fadeIn 0.5s ease-out ${index * 0.1}s forwards`;
    });
}

/* ============================================
   FORM VALIDATION
   ============================================ */

function initializeFormValidation() {
    const forms = document.querySelectorAll('form');
    
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const inputs = form.querySelectorAll('input[required], textarea[required]');
            let isValid = true;
            
            inputs.forEach(input => {
                if (input.value.trim() === '') {
                    isValid = false;
                    input.classList.add('is-invalid');
                    showNotification(input.name + ' is required', 'warning');
                }
            });
            
            if (!isValid) {
                e.preventDefault();
            }
        });
    });
}

/* ============================================
   VOTING SYSTEM
   ============================================ */

function initializeVoting() {
    const voteButtons = document.querySelectorAll('.vote-btn');
    
    voteButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            e.preventDefault();
            handleVote(this);
        });
    });
}

function getCSRFToken() {
    let csrfToken = document.querySelector('[name=csrfmiddlewaretoken]')?.value;
    
    if (!csrfToken) {
        // Try to get from meta tag
        csrfToken = document.querySelector('meta[name="csrf-token"]')?.content;
    }
    
    if (!csrfToken) {
        // Try to get from cookie
        const cookies = document.cookie.split(';');
        for (let cookie of cookies) {
            cookie = cookie.trim();
            if (cookie.startsWith('csrftoken=')) {
                csrfToken = cookie.substring('csrftoken='.length);
                break;
            }
        }
    }
    
    return csrfToken;
}

function handleVote(button) {
    const partId = button.dataset.partId;
    const voteType = button.dataset.voteType;
    const csrfToken = getCSRFToken();
    
    const headers = {
        'Content-Type': 'application/x-www-form-urlencoded',
        'X-CSRFToken': csrfToken
    };
    
    const body = new URLSearchParams({
        'vote_type': voteType,
        'csrfmiddlewaretoken': csrfToken
    });
    
    fetch(`/api/vote/${partId}/`, {
        method: 'POST',
        headers: headers,
        body: body
    })
    .then(response => {
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        return response.json();
    })
    .then(data => {
        if (data.success) {
            updateVoteUI(button, data);
            showNotification('Vote recorded!', 'success');
        } else if (data.error) {
            showNotification(data.error, 'danger');
        }
    })
    .catch(error => {
        console.error('Vote error:', error);
        showNotification('Error recording vote', 'danger');
    });
}

function updateVoteUI(button, data) {
    const voteCount = button.querySelector('.vote-count') || button;
    
    // Update vote count
    if (button.querySelector('.vote-count')) {
        button.querySelector('.vote-count').textContent = data.votes;
    }
    
    // Update button state
    if (data.vote_type === 'deleted') {
        button.classList.remove('liked', 'disliked', 'active');
    } else if (data.vote_type === 'like') {
        button.classList.add('liked');
        button.classList.remove('disliked');
    } else if (data.vote_type === 'dislike') {
        button.classList.add('disliked');
        button.classList.remove('liked');
    }
}

/* ============================================
   TOOLTIPS & POPOVERS
   ============================================ */

function initializeTooltips() {
    // Bootstrap tooltips initialization
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
}

/* ============================================
   NOTIFICATIONS
   ============================================ */

function showNotification(message, type = 'info') {
    const alertContainer = document.getElementById('alert-container') || createAlertContainer();
    
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} alert-dismissible fade show`;
    alertDiv.role = 'alert';
    alertDiv.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    alertContainer.appendChild(alertDiv);
    
    // Auto-dismiss after 5 seconds
    setTimeout(() => {
        alertDiv.remove();
    }, 5000);
}

function createAlertContainer() {
    const container = document.createElement('div');
    container.id = 'alert-container';
    container.style.position = 'fixed';
    container.style.top = '80px';
    container.style.right = '20px';
    container.style.zIndex = '1000';
    container.style.maxWidth = '400px';
    document.body.appendChild(container);
    return container;
}

/* ============================================
   SEARCH & FILTERS
   ============================================ */

function initializeSearch() {
    const searchForm = document.querySelector('form.search-form');
    if (searchForm) {
        const inputs = searchForm.querySelectorAll('input, select');
        inputs.forEach(input => {
            input.addEventListener('change', function() {
                // Optional: real-time search
            });
        });
    }
}

/* ============================================
   WORD COUNT
   ============================================ */

function initializeWordCounter() {
    const textareas = document.querySelectorAll('textarea');
    
    textareas.forEach(textarea => {
        textarea.addEventListener('input', function() {
            const wordCount = this.value.trim().split(/\s+/).filter(word => word.length > 0).length;
            const minWords = parseInt(this.getAttribute('minlength')) || 0;
            
            if (wordCount < minWords) {
                this.classList.add('is-invalid');
            } else {
                this.classList.remove('is-invalid');
            }
        });
    });
}

/* ============================================
   LOADING STATES
   ============================================ */

function showLoading(element) {
    const originalHTML = element.innerHTML;
    element.innerHTML = '<span class="spinner"></span> Loading...';
    element.disabled = true;
    return originalHTML;
}

function hideLoading(element, originalHTML) {
    element.innerHTML = originalHTML;
    element.disabled = false;
}

/* ============================================
   STORY BRANCH VISUALIZATION
   ============================================ */

function visualizeStoryBranch(partId) {
    fetch(`/api/story-branch/${partId}/`)
        .then(response => response.json())
        .then(data => {
            console.log('Story structure:', data);
            // Can be extended to draw branch visualization
        })
        .catch(error => console.error('Error fetching story branch:', error));
}

/* ============================================
   MODAL HELPERS
   ============================================ */

function showModal(modalId) {
    const modal = new bootstrap.Modal(document.getElementById(modalId));
    modal.show();
}

function hideModal(modalId) {
    const modal = bootstrap.Modal.getInstance(document.getElementById(modalId));
    if (modal) {
        modal.hide();
    }
}

/* ============================================
   LOCAL STORAGE HELPERS
   ============================================ */

function saveToLocalStorage(key, value) {
    try {
        localStorage.setItem(key, JSON.stringify(value));
    } catch (error) {
        console.error('Error saving to localStorage:', error);
    }
}

function getFromLocalStorage(key) {
    try {
        return JSON.parse(localStorage.getItem(key));
    } catch (error) {
        console.error('Error reading from localStorage:', error);
        return null;
    }
}

/* ============================================
   DEBOUNCE FUNCTION
   ============================================ */

function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

/* ============================================
   ACCESSIBILITY HELPERS
   ============================================ */

function makeElementAccessible(element, label) {
    if (!element.getAttribute('aria-label')) {
        element.setAttribute('aria-label', label);
    }
}

/* ============================================
   PAGE VISIBILITY
   ============================================ */

document.addEventListener('visibilitychange', function() {
    if (document.hidden) {
        console.log('Page hidden');
    } else {
        console.log('Page visible');
    }
});

/* ============================================
   KEYBOARD SHORTCUTS
   ============================================ */

document.addEventListener('keydown', function(e) {
    // Ctrl/Cmd + K for search
    if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
        e.preventDefault();
        const searchInput = document.querySelector('input[placeholder*="search"]');
        if (searchInput) {
            searchInput.focus();
        }
    }
    
    // Escape to close modals
    if (e.key === 'Escape') {
        const openModal = document.querySelector('.modal.show');
        if (openModal) {
            const modal = bootstrap.Modal.getInstance(openModal);
            if (modal) modal.hide();
        }
    }
});

/* ============================================
   SMOOTH SCROLL
   ============================================ */

document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

/* ============================================
   LOGGER
   ============================================ */

const log = {
    info: function(message) {
        console.log('%c[INFO]', 'color: #3498db', message);
    },
    success: function(message) {
        console.log('%c[SUCCESS]', 'color: #2ecc71', message);
    },
    warning: function(message) {
        console.log('%c[WARNING]', 'color: #f39c12', message);
    },
    error: function(message) {
        console.log('%c[ERROR]', 'color: #e74c3c', message);
    }
};
