// Safely attach handlers after DOM is ready
document.addEventListener("DOMContentLoaded", function () {
  const title = document.querySelector(".title");
  const coursLink = document.querySelector(".cours-link");

  if (coursLink) {
    coursLink.addEventListener("click", function (e) {
      // defensive: make sure title exists and compare trimmed, lowercase text
      const txt =
        title && title.textContent
          ? title.textContent.trim().toLowerCase()
          : "";
      if (txt === "cours") {
        coursLink.classList.add("kongo");
      } else {
        // keep a friendly message; avoid blocking runtime with thrown errors
        alert("yo pas sa man");
      }
    });
  }

  // Navbar mobile toggle
  const toggle = document.getElementById("nav-toggle");
  const mobile = document.getElementById("mobile-menu");
  const menu = document.getElementById("nav-menu");
  const actions = document.getElementById("nav-actions");
  if (toggle) {
    toggle.addEventListener("click", function () {
      if (mobile) mobile.classList.toggle("hidden");
      if (menu) menu.classList.toggle("hidden");
      if (actions) actions.classList.toggle("hidden");
    });
  }
});
