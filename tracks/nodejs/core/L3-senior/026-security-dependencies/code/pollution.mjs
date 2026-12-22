function merge(target, source) {
  for (const key of Object.keys(source)) {
    if (typeof source[key] === 'object' && source[key] !== null) {
      target[key] ??= {};
      merge(target[key], source[key]);
    } else {
      target[key] = source[key];
    }
  }
  return target;
}

const body = JSON.parse('{"theme": "dark", "__proto__": {"isAdmin": true}}');
merge({}, body);

const visitor = { name: 'Lan' };
console.log('visitor.isAdmin:', visitor.isAdmin);
delete Object.prototype.isAdmin;
