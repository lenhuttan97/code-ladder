for (let i = 1; i <= 3; i++) { console.log("i=", i); }

let n = 0;
while (n < 3) { console.log("n=", n); n++; }

let fruits = ["táo", "xoài"];
for (let qua of fruits) { console.log("qua:", qua); }

for (let chu of "ab") { console.log("chu:", chu); }

for (let i = 1; i <= 5; i++) { if (i === 3) { break; } console.log("b:", i); }

for (let i = 1; i <= 3; i++) { if (i === 2) { continue; } console.log("c:", i); }
