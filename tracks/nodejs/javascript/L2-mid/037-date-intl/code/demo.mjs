const meeting = new Date('2026-03-01T14:30:00+07:00');

console.log(meeting.toISOString());
console.log(meeting.getTime());

const show = (timeZone) =>
  new Intl.DateTimeFormat('vi-VN', { dateStyle: 'full', timeStyle: 'short', timeZone }).format(meeting);

console.log(show('Asia/Ho_Chi_Minh'));
console.log(show('America/New_York'));
