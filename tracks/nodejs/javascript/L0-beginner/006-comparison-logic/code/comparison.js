const tuoi = 19;
const maNhap = '5';
console.log('Đủ 18 tuổi:', tuoi >= 18);
console.log('Mã nhập === 5:', maNhap === 5);
console.log('Đổi sang số rồi so:', Number(maNhap) === 5);

const coThe = false;
const laSinhNhat = true;
console.log('Giảm giá:', coThe || laSinhNhat);
console.log('Quà tặng:', coThe && laSinhNhat);
console.log('Mời làm thẻ:', !coThe);

const ghiChu = '';
const soDuong = 0;
console.log('Ghi chú:', ghiChu || 'không có');
console.log('Đường (dùng ||):', soDuong || 2);
console.log('Đường (dùng ??):', soDuong ?? 2);
