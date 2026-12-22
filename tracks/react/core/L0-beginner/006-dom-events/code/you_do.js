const chosen = document.querySelector("#chosen");

for (const button of document.querySelectorAll(".vote")) {
  button.addEventListener("click", (event) => {
    chosen.textContent = `Bạn chọn ${event.target.textContent}`;
  });
}
