const name = document.querySelector("#name").value;

document.querySelector("#hello").addEventListener("click", () => {
  document.querySelector("#message").textContent = `Chào ${name}!`;
});
