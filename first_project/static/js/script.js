// Navbar change background on scroll
window.addEventListener('scroll', function () {
    const navbar = document.querySelector('.navbar');
    if (window.scrollY > 50) {
        navbar.classList.add('scrolled');
    } else {
        navbar.classList.remove('scrolled');
    }
});
// Fade-in only when visible
const cards = document.querySelectorAll(".testimonial-card");

function handleScroll() {
    cards.forEach(card => {
        const rect = card.getBoundingClientRect();
        if (rect.top < window.innerHeight - 100) {
            card.style.animationPlayState = "running";
        }
    });
}

window.addEventListener("scroll", handleScroll);
handleScroll();
