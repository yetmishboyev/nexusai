// Sidebar active state
document.querySelectorAll('.nav-link').forEach(link => {
  if (link.href === window.location.href) {
    link.classList.add('active');
  }
});

// Smooth scroll for anchor links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
  anchor.addEventListener('click', function(e) {
    const target = document.querySelector(this.getAttribute('href'));
    if (target) {
      e.preventDefault();
      target.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  });
});

// Number formatting utility
function formatNumber(n) {
  if (n >= 1_000_000_000) return (n / 1_000_000_000).toFixed(1) + 'B';
  if (n >= 1_000_000) return (n / 1_000_000).toFixed(1) + 'M';
  if (n >= 1_000) return (n / 1_000).toFixed(0) + 'K';
  return n.toLocaleString();
}

// Toast notification
function showToast(message, type = 'info') {
  const colors = {
    info: 'bg-primary-500/20 border-primary-500/30 text-primary-300',
    success: 'bg-emerald-500/20 border-emerald-500/30 text-emerald-300',
    error: 'bg-rose-500/20 border-rose-500/30 text-rose-300',
  };
  const icons = { info: 'info-circle', success: 'check-circle', error: 'exclamation-circle' };

  const toast = document.createElement('div');
  toast.className = `fixed bottom-6 right-6 z-50 flex items-center gap-3 px-4 py-3 rounded-xl border ${colors[type]} backdrop-blur-md shadow-xl`;
  toast.innerHTML = `<i class="fas fa-${icons[type]} text-sm"></i><span class="text-sm font-medium">${message}</span>`;
  toast.style.animation = 'fadeIn 0.3s ease-out';
  document.body.appendChild(toast);
  setTimeout(() => { toast.style.opacity = '0'; toast.style.transform = 'translateY(8px)';
    toast.style.transition = 'all 0.3s'; setTimeout(() => toast.remove(), 300); }, 3500);
}
