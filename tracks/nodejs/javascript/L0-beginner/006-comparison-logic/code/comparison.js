const age = 19;
const inputCode = '5';
console.log('Đủ 18 tuổi:', age >= 18);
console.log('Mã nhập === 5:', inputCode === 5);
console.log('Đổi sang số rồi so:', Number(inputCode) === 5);

const hasCard = false;
const isBirthday = true;
console.log('Giảm giá:', hasCard || isBirthday);
console.log('Quà tặng:', hasCard && isBirthday);
console.log('Mời làm thẻ:', !hasCard);

const note = '';
const sugarSpoons = 0;
console.log('Ghi chú:', note || 'không có');
console.log('Đường (dùng ||):', sugarSpoons || 2);
console.log('Đường (dùng ??):', sugarSpoons ?? 2);
