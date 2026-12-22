const animal = {
  legs: 4,
  describe() {
    return `${this.name} có ${this.legs} chân`;
  },
};

const cat = Object.create(animal);
cat.name = 'Mèo';

const bird = Object.create(animal);
bird.name = 'Chim';
bird.legs = 2;

console.log(cat.describe());
console.log(bird.describe());
console.log('own keys of cat:', Object.keys(cat));
console.log('legs is inherited:', 'legs' in cat, Object.hasOwn(cat, 'legs'));
console.log('animal unchanged:', animal.legs);
