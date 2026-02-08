
// Define the toggleNavbar function
function toggleNavbar() {
    const navbarLinks = document.querySelector('.navbar-links');
    navbarLinks.classList.toggle('active');
}


// registration form validation

function validateNameInput(input) {
   
    input.value = input.value.replace(/[^a-zA-Z]/g, '');
}