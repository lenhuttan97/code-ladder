const drinks = [
  { name: "Trà", price: 30000 },
  { name: "Cà phê", price: 25000 },
  { name: "Nước cam", price: 40000 },
];

const list = document.querySelector("#prices");
for (const drink of drinks) {
  const item = document.createElement("li");
  item.textContent = `${drink.name}: ${drink.price} đ`;
  list.append(item);
}
document.querySelector("#count").textContent = `Có ${drinks.length} món`;
