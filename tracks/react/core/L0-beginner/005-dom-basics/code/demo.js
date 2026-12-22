const title = document.querySelector("#title");
console.log(title.textContent);
title.textContent = "Menu hôm nay";

const menu = document.querySelector("#menu");
const juice = document.createElement("li");
juice.className = "drink";
juice.textContent = "Nước cam";
menu.append(juice);

const drinks = document.querySelectorAll(".drink");
console.log(drinks.length);
for (const drink of drinks) {
  console.log(drink.textContent);
}

drinks[1].classList.add("sold-out");
drinks[0].remove();
console.log(menu.children.length);
