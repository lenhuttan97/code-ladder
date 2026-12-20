// broken_div0.js — máy tính đơn giản, không kiểm tra chia cho 0
// Chạy: node broken_div0.js  -> in 10 / 0 = Infinity

function calc(a, op, b) {
  if (op === "/") {
    return a / b;   // không kiểm tra b === 0
  }
  return a + b;
}

console.log("10 / 0 =", calc(10, "/", 0));
