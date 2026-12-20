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
