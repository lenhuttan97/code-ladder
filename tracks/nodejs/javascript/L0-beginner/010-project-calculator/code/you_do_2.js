// you_do_2.js — định dạng đầu ra: "a op b = kết quả"
// Cách chạy: node you_do_2.js 6 + 3   -> 6 + 3 = 9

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

if (aStr === undefined || op === undefined || bStr === undefined) {
  console.log("Lỗi: cần 3 đối số");
} else if (Number.isNaN(a) || Number.isNaN(b)) {
  console.log("Lỗi: đối số không phải số");
} else {
  const result = calc(a, op, b);
  if (typeof result === "string") {
    console.log(result);
  } else {
    console.log(aStr + " " + op + " " + bStr + " = " + result);
  }
}
