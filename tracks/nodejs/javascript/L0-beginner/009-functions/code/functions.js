function chao(ten) {
  console.log("Xin chào, " + ten);
}
chao("Lan");

function cong(a, b) {
  return a + b;
}
console.log(cong(2, 3));

function chuoiDai(s) {
  return s.length;
}
console.log(chuoiDai("tôi yêu javascript"));

function chaoMacDinh(ten = "bạn") {
  console.log("Xin chào, " + ten);
}
chaoMacDinh();
chaoMacDinh("Lan");

const nhan = (a, b) => a * b;
console.log(nhan(3, 4));

const hoa = (cau) => cau.toUpperCase();
console.log(hoa("toi"));

console.log(cong);
