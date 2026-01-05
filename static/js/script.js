const title = document.querySelector(".title");
const coursLink = document.querySelector(".cours-link");

coursLink.onclick = function () {
  if (title.textContent == "cours") {
    coursLink.classList.add("kongo");
  } else {
    alert(" yo pas sa man");
  }
};
