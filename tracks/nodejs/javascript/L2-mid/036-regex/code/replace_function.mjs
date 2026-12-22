const template = 'Chào {name}, bạn có {count} tin nhắn. {unknown}';
const values = { name: 'Lan', count: 3 };

console.log(template.replace(/\{(\w+)\}/g, (whole, key) => values[key] ?? whole));
