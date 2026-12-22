const vnd = new Intl.NumberFormat('vi-VN', { style: 'currency', currency: 'VND' });
const usd = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD' });
console.log(vnd.format(1250000), '|', usd.format(1250.5));

const relative = new Intl.RelativeTimeFormat('vi', { numeric: 'auto' });
console.log(relative.format(-1, 'day'), '|', relative.format(3, 'hour'));

const names = ['Ánh', 'Bình', 'An', 'Đức', 'Dung'];
console.log('sort():          ', names.toSorted());
console.log('Intl.Collator vi:', names.toSorted(new Intl.Collator('vi').compare));
