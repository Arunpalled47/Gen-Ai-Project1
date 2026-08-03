document.addEventListener('DOMContentLoaded', () => {
  // Theme Switcher Logic
  const themeToggleBtn = document.getElementById('themeToggle');
  const savedTheme = localStorage.getItem('theme') || 'dark';

  if (savedTheme === 'light') {
    document.documentElement.setAttribute('data-theme', 'light');
  }

  if (themeToggleBtn) {
    themeToggleBtn.addEventListener('click', () => {
      const currentTheme = document.documentElement.getAttribute('data-theme');
      const newTheme = currentTheme === 'light' ? 'dark' : 'light';
      document.documentElement.setAttribute('data-theme', newTheme);
      localStorage.setItem('theme', newTheme);
    });
  }

  // Contact Form AJAX Handler
  const form = document.getElementById('contactForm');
  const messageBox = document.getElementById('formMessage');
  const submissionsList = document.getElementById('submissionsList');

  if (form) {
    form.addEventListener('submit', async (event) => {
      event.preventDefault();
      
      const submitBtn = form.querySelector('button[type="submit"]');
      const formData = new FormData(form);
      const payload = Object.fromEntries(formData.entries());

      messageBox.className = 'form-message';
      messageBox.textContent = 'Sending message...';
      if (submitBtn) submitBtn.disabled = true;

      try {
        const response = await fetch('/api/contact', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload),
        });

        const data = await response.json();

        if (response.ok && data.success) {
          messageBox.className = 'form-message success';
          messageBox.textContent = data.message || 'Thanks for reaching out!';
          form.reset();

          // Append to live submissions list if present on page
          if (submissionsList && data.contact) {
            const noSubmissions = submissionsList.querySelector('.no-submissions');
            if (noSubmissions) {
              noSubmissions.remove();
            }

            const newLi = document.createElement('li');
            newLi.className = 'submission-item';
            newLi.innerHTML = `
              <div class="submission-title"><strong>${escapeHtml(data.contact.name)}</strong></div>
              <div class="submission-subject">${escapeHtml(data.contact.subject)}</div>
            `;
            submissionsList.prepend(newLi);
          }
        } else {
          messageBox.className = 'form-message error';
          messageBox.textContent = data.message || 'Unable to submit message.';
        }
      } catch (error) {
        console.error('Contact form submission error:', error);
        messageBox.className = 'form-message error';
        messageBox.textContent = 'Network error. Please try again later.';
      } finally {
        if (submitBtn) submitBtn.disabled = false;
      }
    });
  }

  function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
  }
});
