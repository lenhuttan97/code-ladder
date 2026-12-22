const order = {
  created: new Date('2026-12-01T00:00:00Z'),
  tags: new Set(['new']),
  note: undefined,
  items: [{ name: 'pen' }],
};
order.self = order;

const shallow = { ...order };
const deep = structuredClone(order);
deep.items[0].name = 'book';

console.log('shallow shares items:', shallow.items === order.items);
console.log('deep:', order.items[0].name, deep.created instanceof Date, deep.tags.has('new'), deep.self === deep);

delete order.self;
const viaJson = JSON.parse(JSON.stringify(order));
console.log('JSON:', typeof viaJson.created, viaJson.tags, 'note' in viaJson);
