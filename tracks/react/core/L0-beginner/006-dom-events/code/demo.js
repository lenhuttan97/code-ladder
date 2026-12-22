let cups = 0;
const count = document.querySelector("#count");
const nameInput = document.querySelector("#name");
const hint = document.querySelector("#hint");
const message = document.querySelector("#message");

document.querySelector("#add").addEventListener("click", () => {
  cups += 1;
  count.textContent = cups;
});

nameInput.addEventListener("input", (event) => {
  hint.textContent = `${event.target.value.length} ký tự`;
});

document.querySelector("#order").addEventListener("submit", (event) => {
  event.preventDefault();
  const name = nameInput.value.trim();
  if (name === "" || cups === 0) {
    message.textContent = "Cần tên và ít nhất một ly.";
    return;
  }
  message.textContent = `${name} đã đặt ${cups} ly.`;
});
