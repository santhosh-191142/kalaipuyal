document.addEventListener('DOMContentLoaded', function () {
  const form = document.getElementById('contactForm');
  if (!form) return;

  form.addEventListener('submit', function (event) {
    event.preventDefault();
    const name = form.querySelector('#name').value.trim();
    const service = form.querySelector('#service').value;
    if (!name) {
      alert('Please enter your name.');
      return;
    }

    alert(`Thank you, ${name}! We have received your request for ${service}. We will contact you soon.`);
    form.reset();
  });
});
