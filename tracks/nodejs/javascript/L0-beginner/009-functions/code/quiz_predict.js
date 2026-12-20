function cong(a, b) {
  return a + b;
}
console.log(cong(2, 3));
console.log(cong);
function chaoMacDinh(ten = "ban") {
  console.log("Xin chào, " + ten);
}
chaoMacDinh();
const nhan = (a, b) => { return a * b; };
console.log(nhan(3, 4));
function nhan2(a, b) {
  a * b;
}
console.log(nhan2(3, 4));
console.log(xin(5));
function xin(ten) {
  return "chao " + ten;
}
try {
  console.log(tinh(2, 3));
} catch (e) {
  console.log(e.name + ": " + e.message);
}
const tinh = (a, b) => a + b;
