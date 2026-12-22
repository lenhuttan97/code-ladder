const time = '2026-03-01T17:30:00Z';
const hourInVietnam = new Intl.DateTimeFormat('en-GB', { hour: '2-digit', timeZone: 'Asia/Ho_Chi_Minh' });
console.log('hour cut from the text:', time.slice(11, 13), '| hour in Vietnam:', hourInVietnam.format(new Date(time)));

const messages = ['order 1024 timed out', 'order 1031 timed out'];
console.log('kinds without a pattern:', new Set(messages).size);
console.log('kinds with a pattern:   ', new Set(messages.map((text) => text.replace(/\d+/g, '#'))).size);

console.log('sort() without a function:', [9, 10].sort());
