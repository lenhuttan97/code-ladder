// module: used by demo.mjs and the tests
const LINE = /^(?<time>\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z) (?<level>INFO|WARN|ERROR) \[(?<service>[\w-]+)\] (?<message>.+)$/;

export function parseLine(line) {
  const match = line.match(LINE);
  if (match === null) {
    return null;
  }
  const { time, level, service, message } = match.groups;
  const date = new Date(time);
  return Number.isNaN(date.getTime()) ? null : { date, level, service, message };
}

export function* parseLines(text) {
  for (const line of text.split('\n')) {
    if (line.trim() !== '') {
      yield parseLine(line);
    }
  }
}

const increase = (counts, key) => counts.set(key, (counts.get(key) ?? 0) + 1);

export function summarise(entries, timeZone = 'Asia/Ho_Chi_Minh') {
  const hour = new Intl.DateTimeFormat('en-GB', { hour: '2-digit', hourCycle: 'h23', timeZone });
  const report = { total: 0, skipped: 0, errorsByHour: new Map(), errorsByService: new Map(), kinds: new Set() };

  for (const entry of entries) {
    if (entry === null) {
      report.skipped += 1;
      continue;
    }
    report.total += 1;
    if (entry.level === 'ERROR') {
      increase(report.errorsByHour, hour.format(entry.date));
      increase(report.errorsByService, entry.service);
      report.kinds.add(entry.message.replace(/\d+/g, '#'));
    }
  }
  return report;
}

export const sortByCount = (counts) => [...counts].sort(([a, x], [b, y]) => y - x || a.localeCompare(b));

export function render({ total, skipped, errorsByHour, errorsByService, kinds }) {
  const table = (counts) => counts.map(([key, count]) => `  ${key.padEnd(8)} ${'#'.repeat(count)} ${count}`);
  return [
    `${total} dòng hợp lệ, bỏ qua ${skipped}`,
    'Lỗi theo giờ (Việt Nam):',
    ...table([...errorsByHour].sort()),
    'Lỗi theo dịch vụ:',
    ...table(sortByCount(errorsByService)),
    `Loại lỗi: ${[...kinds].join('; ')}`,
  ].join('\n');
}
