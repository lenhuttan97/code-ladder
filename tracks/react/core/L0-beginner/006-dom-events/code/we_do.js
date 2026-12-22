const price = document.querySelector("#price");
const total = document.querySelector("#total");

function showTotal() {
  total.textContent = Number(price.value) * 3;
}

price.addEventListener("input", showTotal);

document.querySelector("#reset").addEventListener("click", () => {
  price.value = 30000;
  showTotal();
});
