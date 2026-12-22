process.env.TZ = 'America/New_York';

console.log('month 1 is February:', new Date(2026, 1, 1).toDateString());
console.log('date only means UTC:', new Date('2026-03-01').toDateString());
console.log('with a time means local:', new Date('2026-03-01T00:00').toDateString());

const invalid = new Date('hôm nay');
console.log('no error on bad input:', String(invalid), Number.isNaN(invalid.getTime()));

const rolled = new Date('2026-01-31T00:00:00Z');
rolled.setUTCMonth(1);
console.log('January 31 plus a month:', rolled.toISOString().slice(0, 10));

const a = new Date(0);
const b = new Date(0);
console.log('same moment:', a === b, a.getTime() === b.getTime());
