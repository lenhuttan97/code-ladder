class Point {
  constructor(x, y, label = null) {
    this.x = x;
    this.y = y;
    this.label = label;
  }
}

console.log(Object.keys(new Point(1, 2)), Object.keys(new Point(1, 2, 'home')));
