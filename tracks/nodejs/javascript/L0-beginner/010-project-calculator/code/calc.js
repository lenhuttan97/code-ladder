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
  console.log("Lỗi: cần 3 đối số, ví dụ: node calc.js 6 + 3");
} else {
  const a = parse(aStr);
  const b = parse(bStr);
  if (Number.isNaN(a) || Number.isNaN(b)) {
    console.log("Lỗi: đối số không phải số");
  } else {
    const result = calc(a, op, b);
    if (typeof result === "string") {
      console.log(result);
    } else {
      console.log(formatResult(result));
    }
  }
}
