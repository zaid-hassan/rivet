// core/static/core/js/main.js
const mobileBtn = document.getElementById('mobile-menu-btn');
const mobileMenu = document.getElementById('mobile-menu');

if (mobileBtn && mobileMenu) {
  mobileBtn.addEventListener('click', () => {
    mobileMenu.classList.toggle('hidden');
  });
  mobileMenu.querySelectorAll('a').forEach(link => {
    link.addEventListener('click', () => mobileMenu.classList.add('hidden'));
  });
}

// Parse platforms JSON passed safely from Django template
const platformsList = JSON.parse(document.getElementById('platforms-data').textContent);
const platformMap = Object.fromEntries(platformsList.map(p => [p.id, p]));

function selectPlatform(key) {
  const data = platformMap[key];
  if (!data) return;

  document.querySelectorAll('.platform-card').forEach(card => {
    card.classList.remove('border-blue-600', 'bg-blue-50/40', 'ring-2', 'ring-blue-600/20');
    card.classList.add('border-slate-200', 'bg-white');
  });

  const activeBtn = document.getElementById('btn-' + key);
  if (activeBtn) {
    activeBtn.classList.remove('border-slate-200', 'bg-white');
    activeBtn.classList.add('border-blue-600', 'bg-blue-50/40', 'ring-2', 'ring-blue-600/20');
  }

  document.getElementById('platform-detail-badge').textContent = data.badge;
  document.getElementById('platform-detail-title').textContent = `${data.name} ${data.role}`;
  document.getElementById('platform-detail-desc').textContent = data.focus;
}

function presetStatus(statusValue) {
  const select = document.getElementById('id_selling_status');
  if (select) select.value = statusValue;
}

// AJAX Form Submission to Django backend
const form = document.getElementById('consultation-form');
const successBox = document.getElementById('form-success');
const submitBtn = document.getElementById('submit-btn');

if (form) {
  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    submitBtn.disabled = true;
    submitBtn.textContent = 'Submitting...';

    try {
      const formData = new FormData(form);
      const response = await fetch(form.action, {
        method: 'POST',
        body: formData,
        headers: {
          'X-Requested-With': 'XMLHttpRequest',
        },
      });

      const result = await response.json();

      if (response.ok && result.status === 'ok') {
        const waMessage = encodeURIComponent(
          `Hi RIVET Team, I just submitted a consultation request (#${result.lead_id}).\n` +
          `Name: ${result.full_name}\n` +
          `Business: ${result.business_name}\n` +
          `Status: ${result.selling_status_label}\n` +
          `Marketplace: ${result.marketplace_label}\n` +
          `Details: ${result.message || 'N/A'}`
        );

        document.getElementById('success-summary').textContent =
          `Thank you, ${result.full_name}. Your consultation inquiry (#${result.lead_id}) for ${result.business_name} (${result.marketplace_label}) has been saved to our system.`;
        document.getElementById('whatsapp-handoff').href = `https://wa.me/919999999999?text=${waMessage}`;

        form.classList.add('hidden');
        successBox.classList.remove('hidden');
      } else {
        alert('Please check your form entries and try again.');
      }
    } catch (err) {
      alert('Network error while submitting form. Please try again.');
    } finally {
      submitBtn.disabled = false;
      submitBtn.textContent = 'Get Started Today';
    }
  });
}

function resetConsultationForm() {
  form.reset();
  successBox.classList.add('hidden');
  form.classList.remove('hidden');
}