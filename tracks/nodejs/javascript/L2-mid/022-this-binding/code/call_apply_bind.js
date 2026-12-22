function introduce(greeting, mark) {
  return `${greeting}, tôi là ${this.name}${mark}`;
}
const lan = { name: 'Lan' };

console.log(introduce.call(lan, 'Chào', '!'));
console.log(introduce.apply(lan, ['Chào', '?']));

const lanIntroduces = introduce.bind(lan, 'Xin chào');
console.log(lanIntroduces('.'));
console.log('bind cannot be undone:', lanIntroduces.call({ name: 'Minh' }, '.'));
