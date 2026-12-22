const lan = {
  name: 'Lan',
  greet() {
    return `Tôi là ${this.name}`;
  },
};
const minh = { name: 'Minh', greet: lan.greet };

console.log(lan.greet());
console.log(minh.greet());
