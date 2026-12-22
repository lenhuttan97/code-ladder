const PHONE = /^0\d{9}$/;

console.log(['0901234567', '090123456', '0901234567x', ' 0901234567'].map((text) => PHONE.test(text)));
