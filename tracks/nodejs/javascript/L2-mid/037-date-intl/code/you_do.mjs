// module: solutions for the exercises
const DAY = 24 * 60 * 60 * 1000;

export function daysUntil(dateText, today) {
  return Math.round((Date.parse(`${dateText}T00:00:00Z`) - Date.parse(`${today}T00:00:00Z`)) / DAY);
}

export function isRealDate(text) {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(text)) {
    return false;
  }
  const date = new Date(`${text}T00:00:00Z`);
  return !Number.isNaN(date.getTime()) && date.toISOString().startsWith(text);
}

const UNITS = [['day', DAY], ['hour', DAY / 24], ['minute', DAY / 1440], ['second', 1000]];

export function timeAgo(date, now) {
  const elapsed = now - date;
  const [unit, size] = UNITS.find(([, length]) => elapsed >= length) ?? ['second', 1000];
  return new Intl.RelativeTimeFormat('vi', { numeric: 'auto' }).format(-Math.floor(elapsed / size), unit);
}
