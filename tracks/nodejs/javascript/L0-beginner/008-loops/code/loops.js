for (let i = 1; i <= 3; i++) {
  console.log("i =", i);
}

let n = 3;
while (n > 0) {
  console.log("n =", n);
  n--;
}

const fruits = ["táo", "xoài"];
for (const qua of fruits) {
  console.log("quả:", qua);
}

for (const chu of "ab") {
  console.log("chữ:", chu);
}

for (let i = 1; i <= 5; i++) {
  if (i === 3) {
    break;
  }
  console.log("break:", i);
}

for (let i = 1; i <= 3; i++) {
  if (i === 2) {
    continue;
  }
  console.log("continue:", i);
}
