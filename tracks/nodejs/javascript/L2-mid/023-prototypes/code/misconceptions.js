const base = { tags: [] };
const first = Object.create(base);
const second = Object.create(base);
first.tags.push('sale');
console.log('shared array:', second.tags);

const settings = Object.create({ inherited: 1 });
settings.own = 2;
const seen = [];
for (const key in settings) {
  seen.push(key);
}
console.log('for...in:', seen, '| Object.keys:', Object.keys(settings));

function User(name) {
  this.name = name;
}
User.prototype.hello = () => typeof this.name;
console.log('arrow on a prototype:', new User('Lan').hello());

const scores = { lan: 9 };
console.log('in finds inherited names:', 'toString' in scores, Object.hasOwn(scores, 'toString'));
