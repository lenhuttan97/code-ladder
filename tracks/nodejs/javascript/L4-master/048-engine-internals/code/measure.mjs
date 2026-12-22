// module: timings differ on every machine, so run this by hand.
const COUNT = 1_000_000;

const sameShape = Array.from({ length: 1000 }, (_, i) => ({ id: i, x: i, y: 1 }));
const manyShapes = Array.from({ length: 1000 }, (_, i) => {
  const point = {};
  point[`extra${i % 40}`] = 0;
  point.x = i;
  point.y = 1;
  return point;
});

function sum(points) {
  let total = 0;
  for (const point of points) total += point.x + point.y;
  return total;
}

function time(label, points) {
  const work = new Function('points', `return (${sum.toString()})(points)`);
  for (let i = 0; i < 200; i++) work(points);
  const start = performance.now();
  for (let i = 0; i < COUNT / 1000; i++) work(points);
  console.log(`${label}: ${(performance.now() - start).toFixed(1)} ms`);
}

time('one shape  ', sameShape);
time('forty shapes', manyShapes);
