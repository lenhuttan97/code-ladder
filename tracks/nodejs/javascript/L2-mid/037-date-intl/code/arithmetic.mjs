const DAY = 24 * 60 * 60 * 1000;

const start = new Date('2026-02-27T00:00:00Z');
const end = new Date('2026-03-02T00:00:00Z');
console.log('days between:', (end - start) / DAY);

const nextWeek = new Date(start);
nextWeek.setUTCDate(nextWeek.getUTCDate() + 7);
console.log('a week later:', nextWeek.toISOString().slice(0, 10), '| original:', start.toISOString().slice(0, 10));
