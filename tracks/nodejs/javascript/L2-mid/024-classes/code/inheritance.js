class Shape {
  constructor(name) {
    this.name = name;
  }

  area() {
    throw new Error(`${this.constructor.name} must implement area()`);
  }

  describe() {
    return `${this.name}: ${this.area()}`;
  }
}

class Rectangle extends Shape {
  constructor(width, height) {
    super('Chữ nhật');
    this.width = width;
    this.height = height;
  }

  area() {
    return this.width * this.height;
  }
}

class Square extends Rectangle {
  constructor(side) {
    super(side, side);
    this.name = 'Vuông';
  }

  describe() {
    return `${super.describe()} (cạnh ${this.width})`;
  }
}

for (const shape of [new Rectangle(2, 3), new Square(4)]) {
  console.log(shape.describe());
}
console.log(typeof Square, Object.getPrototypeOf(Square.prototype) === Rectangle.prototype);
