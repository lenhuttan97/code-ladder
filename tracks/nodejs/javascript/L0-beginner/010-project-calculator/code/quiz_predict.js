// quiz_predict.js — sinh output cau doan o quiz (chay thuc ham calc)
// Q5: node calc.js 6 + 3
// Q6: node calc.js 10 / 0
// Q8: node calc.js abc + 2
// Q9: node calc.js (khong co doi so)

function parse(text) {
  return Number(text);
}

function calc(a, op, b) {
  if (op === "+") {
    return a + b;
  } else if (op === "-") {
    return a - b;
  } else if (op === "*") {
    return a * b;
  } else if (op === "/") {
    if (b === 0) {
      return "Lỗi: chia cho 0";
    }
    return a / b;
  } else if (op === "%") {
    if (b === 0) {
      return "Lỗi: chia cho 0";
    }
    return a % b;
  } else {
    return "Lỗi: phép toán không hỗ trợ";
  }
}

function formatResult(result) {
  return "Kết quả: " + result;
}

// Q5
const d1 = parse("6");
const op1 = "+";
const d2 = parse("3");
const r1 = calc(d1, op1, d2);
console.log(formatResult(r1));

// Q6
const d3 = parse("10");
const d4 = parse("0");
const r2 = calc(d3, "/", d4);
console.log(r2);

// Q8
const d5 = parse("abc");
const d6 = parse("2");
if (Number.isNaN(d5) || Number.isNaN(d6)) {
  console.log("Lỗi: đối số không phải số");
}

// Q9
console.log("Lỗi: cần 3 đối số (số phép_tính số), ví dụ: node calc.js 6 + 3");
