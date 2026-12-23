for (let i = 1; i <= 3; i++) {
  console.log("i =", i);
}

let n = 3;
while (n > 0) {
  console.log("n =", n);
  n--;
}

const fruits = ["táo", "xoài"];
for (const fruit of fruits) {
  console.log("quả:", fruit);
}

for (const letter of "ab") {
  console.log("chữ:", letter);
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
