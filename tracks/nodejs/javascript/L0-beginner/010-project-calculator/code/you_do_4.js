// you_do_4.js — kiểm tra cả hai số trước khi tính
// Cách chạy: node you_do_4.js 6 + 3   -> Kết quả: 9

function isNumber(x) {
  return !Number.isNaN(x);
}

function calc(a, op, b) {
  if (op === "+") {
    return a + b;
  }
  return "Lỗi: phép toán không hỗ trợ";
}

const aStr = process.argv[2];
const op = process.argv[3];
const bStr = process.argv[4];
const a = Number(aStr);
const b = Number(bStr);

if (!isNumber(a) || !isNumber(b)) {
  console.log("Lỗi: đối số không phải số");
} else {
  const result = calc(a, op, b);
  if (typeof result === "string") {
    console.log(result);
  } else {
    console.log("Kết quả: " + result);
  }
}
