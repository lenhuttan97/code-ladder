const LOG_LINE = /^(?<time>\d{2}:\d{2}:\d{2}) (?<level>INFO|WARN|ERROR) (?<message>.+)$/;

for (const line of ['08:15:02 ERROR cannot connect', 'not a log line']) {
  const match = line.match(LOG_LINE);
  if (match === null) {
    console.log(`skip: ${line}`);
    continue;
  }
  const { time, level, message } = match.groups;
  console.log({ time, level, message });
}

const text = 'trà: 30000, bánh: 45000';
for (const { groups } of text.matchAll(/(?<name>\p{L}+): (?<price>\d+)/gu)) {
  console.log(groups.name, Number(groups.price) * 2);
}
