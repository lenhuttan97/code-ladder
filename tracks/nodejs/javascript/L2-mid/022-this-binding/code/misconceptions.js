'use strict';

const user = {
  name: 'Lan',
  greet() {
    return `Tôi là ${this.name}`;
  },
  arrowGreet: () => `Tôi là ${this.name}`,
  greetAll(names) {
    return names.map(function (other) {
      return `${this.name} chào ${other}`;
    });
  },
};

function attempt(label, action) {
  try {
    console.log(`${label}:`, action());
  } catch (error) {
    console.log(`${label}: ${error.name}: ${error.message}`);
  }
}

const { greet } = user;
attempt('method taken out', () => greet());
attempt('function inside map', () => user.greetAll(['Minh']));
attempt('arrow as a method', () => user.arrowGreet());
attempt('arrow with call', () => user.arrowGreet.call(user));
attempt('bind called immediately', () => typeof user.greet.bind(user));
