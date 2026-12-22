const vehicle = {
  move() {
    return `${this.name} chạy ${this.speed} km/h`;
  },
};
const bike = Object.create(vehicle);
bike.name = 'Xe đạp';
bike.speed = 15;
console.log(bike.move());
