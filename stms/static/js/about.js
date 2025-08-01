// Show Info Button Functionality
document.getElementById("showInfo").addEventListener("click", function () {
  const info = document.getElementById("infoText");
  info.style.display = info.style.display === "none" ? "block" : "none";
});

// Reveal Animation with IntersectionObserver
const reveals = document.querySelectorAll(".reveal");

const observer = new IntersectionObserver((entries) => {
  entries.forEach((entry) => {
    if (entry.isIntersecting) {
      entry.target.classList.add("active");
    }
  });
}, { threshold: 0.1 });

reveals.forEach((reveal) => observer.observe(reveal));
