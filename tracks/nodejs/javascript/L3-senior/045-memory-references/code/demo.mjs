function rename(user) {
  user.name = 'Minh';
}

function replace(user) {
  user = { name: 'An' };
}

const user = { name: 'Lan' };
rename(user);
console.log(user.name);
replace(user);
console.log(user.name);

const a = { n: 1 };
const b = a;
console.log(a === b, a === { n: 1 });
