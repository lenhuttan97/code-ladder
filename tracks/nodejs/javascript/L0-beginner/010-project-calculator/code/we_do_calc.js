// we_do_calc.js — đáp án của phần Cùng làm (đã điền đủ 2 chỗ trống)
// Cách chạy: node we_do_calc.js 10 / 4  -> Kết quả: 2.5
//            node we_do_calc.js 8 / 0  -> Lỗi: chia cho 0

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

const aStr = process.argv[2];
const op = process.argv[3];
const bStr = process.argv[4];

if (aStr === undefined || op === undefined || bStr === undefined) {
  console.log("Lỗi: cần 3 đối số (số phép_tính số), ví dụ: node calc.js 6 + 3");
} else {
  const a = parse(aStr);
  const b = parse(bStr);
  if (Number.isNaN(a) || Number.isNaN(b)) {
    console.log("Lỗi: đối số không phải số");
  } else {
    const ketQua = calc(a, op, b);
    if (typeof ketQua === "string") {
      console.log(ketQua);
    } else {
      console.log(formatResult(ketQua));
    }
  }
}
