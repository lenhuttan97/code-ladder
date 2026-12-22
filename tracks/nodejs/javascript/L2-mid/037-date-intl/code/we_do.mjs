function dayInZone(date, timeZone) {
  return new Intl.DateTimeFormat('en-CA', { dateStyle: 'short', timeZone }).format(date);
}

const lateNight = new Date('2026-03-01T18:30:00Z');
console.log(dayInZone(lateNight, 'UTC'), dayInZone(lateNight, 'Asia/Ho_Chi_Minh'));
