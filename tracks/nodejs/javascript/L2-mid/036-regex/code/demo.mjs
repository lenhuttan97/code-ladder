const text = 'Đơn DH-1024 giao 2026-03-01, đơn DH-7 giao 2026-04-15.';

console.log(/DH-\d+/.test(text));
console.log(text.match(/DH-\d+/)[0]);
console.log(text.match(/DH-\d+/g));
console.log(text.replace(/(\d{4})-(\d{2})-(\d{2})/g, '$3/$2/$1'));
