let diem = 85;
if (diem >= 90) {
  console.log("A");
} else if (diem >= 80) {
  console.log("B");
} else if (diem >= 70) {
  console.log("C");
} else {
  console.log("D");
}

let loai = "B";
let gia;
switch (loai) {
  case "A":
    gia = 100;
    break;
  case "B":
    gia = 70;
    break;
  default:
    gia = 50;
}
console.log(gia);

let tuoi = 20;
let ketQua = tuoi >= 18 ? "đủ tuổi" : "chưa đủ tuổi";
console.log(ketQua);

let x = 0;
let msg = x ? "truthy" : "falsy";
console.log(msg);
