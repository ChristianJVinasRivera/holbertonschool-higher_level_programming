const header = document.querySelector('header');
document.querySelector('#toggle_header').addEventListener('click', () => {
  header.className = header.classList.contains('red') ? 'green' : 'red';
});
