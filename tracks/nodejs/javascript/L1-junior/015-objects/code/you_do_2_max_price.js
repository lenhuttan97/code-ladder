const prices = { trà: 15000, "cà phê": 45000, sữa: 32000 };
const [most] = Object.entries(prices).sort((a, b) => b[1] - a[1]);
console.log(most[0]);
