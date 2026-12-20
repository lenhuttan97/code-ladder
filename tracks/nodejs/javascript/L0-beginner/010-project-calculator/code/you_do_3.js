// you_do_3.js — thêm phép lấy dư %
// Cách chạy: node you_do_3.js 10 % 3   -> Kết quả: 1

function calc(a, op, b) {
  if (op === "%") {
    if (b === 0) {
      return "Lỗi: chia cho 0";
    }
    return a % b;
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
