// you_do_1.js — thêm phép lũy thừa ^
// Cách chạy: node you_do_1.js 2 ^ 5  

function calc(a, op, b) {
  if (op === "^") {
    return a ** b;
  }
  return "Lỗi: phép toán không hỗ trợ";
}

const a = Number(process.argv[2]);
const op = process.argv[3];
const b = Number(process.argv[4]);

if (a === undefined || op === undefined || b === undefined) {
  console.log("Lỗi: cần 3 đối số");
} else if (Number.isNaN(a) || Number.isNaN(b)) {
  console.log("Lỗi: đối số không phải số");
} else {
  const ketQua = calc(a, op, b);
  if (typeof ketQua === "string") {
    console.log(ketQua);
  } else {
    console.log("Kết quả: " + ketQua);
  }
}
