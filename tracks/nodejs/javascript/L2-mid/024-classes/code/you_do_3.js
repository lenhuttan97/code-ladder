class Animal {
  constructor(name) {
    this.name = name;
  }

  speak() {
    return `${this.name} phát ra tiếng`;
  }
}

class Dog extends Animal {
  speak() {
    return `${super.speak()}: gâu`;
  }
}

const rex = new Dog('Rex');
console.log(rex.speak(), rex instanceof Animal);
