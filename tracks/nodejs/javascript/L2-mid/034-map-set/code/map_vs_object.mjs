const byObject = {};
byObject[1] = 'number key';
byObject['1'] = 'string key';
console.log('object keys:', Object.keys(byObject), "| 'constructor' in {}:", 'constructor' in byObject);

const byMap = new Map();
byMap.set(1, 'number key').set('1', 'string key');
const lan = { name: 'Lan' };
byMap.set(lan, 'object key');
console.log('map size:', byMap.size, '|', byMap.get(1), '|', byMap.get(lan));
