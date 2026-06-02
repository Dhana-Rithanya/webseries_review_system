// script.js

document.addEventListener('DOMContentLoaded', () => {
  // Smooth scroll for nav links (if you want to jump to sections later)
  const navLinks = document.querySelectorAll('nav a');
  navLinks.forEach(link => {
    link.addEventListener('click', (e) => {
      e.preventDefault();
      const href = link.getAttribute('href');
      if (href.startsWith('#')) {
        document.querySelector(href).scrollIntoView({ behavior: 'smooth' });
      } else {
        // For normal link, just follow it
        window.location.href = href;
      }
    });
  });

  // Placeholder: You can add client-side search suggestions or filters here later.
});
