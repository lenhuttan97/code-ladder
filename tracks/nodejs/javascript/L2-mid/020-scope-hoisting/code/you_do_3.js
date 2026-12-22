main();

function main() {
  console.log(format(double(21)));
}

function double(n) {
  return n * 2;
}

function format(n) {
  return `Kết quả: ${n}`;
}
