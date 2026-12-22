function thanhTien(gia, soLuong) {
  return gia * soLuong;
}

const giaStr = process.argv[2];
const soLuongStr = process.argv[3];

if (giaStr === undefined || soLuongStr === undefined) {
  console.log("Lỗi: cần giá và số lượng");
} else {
  const gia = Number(giaStr);
  const soLuong = Number(soLuongStr);
  if (Number.isNaN(gia) || Number.isNaN(soLuong)) {
    console.log("Lỗi: đối số không phải số");
  } else {
    console.log("Thành tiền: " + thanhTien(gia, soLuong) + " đồng");
  }
}
