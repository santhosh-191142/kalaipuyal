document.addEventListener('DOMContentLoaded', function () {
  const currentYearElements = document.querySelectorAll('[data-current-year]');
  const year = new Date().getFullYear();
  currentYearElements.forEach((element) => {
    element.textContent = year;
  });

  const revealTargets = document.querySelectorAll('.hero, .service-hero, .service-card, .feature-list li, .lead-section, .site-footer');
  const observer = new IntersectionObserver(
    (entries, obs) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('visible');
          obs.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.15 }
  );

  revealTargets.forEach((target) => observer.observe(target));
});
