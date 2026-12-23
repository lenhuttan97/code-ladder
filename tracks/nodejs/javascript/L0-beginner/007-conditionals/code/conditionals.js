let score = 85;
if (score >= 90) {
  console.log("A");
} else if (score >= 80) {
  console.log("B");
} else if (score >= 70) {
  console.log("C");
} else {
  console.log("D");
}

let category = "B";
let price;
switch (category) {
  case "A":
    price = 100;
    break;
  case "B":
    price = 70;
    break;
  default:
    price = 50;
}
console.log(price);

let age = 20;
let result = age >= 18 ? "đủ tuổi" : "chưa đủ tuổi";
console.log(result);

let x = 0;
let msg = x ? "truthy" : "falsy";
console.log(msg);
