export function getOrInsert(map, key, value) {
  if (!map.has(key)) map.set(key, value);
  return map.get(key);
}

const byCity = new Map();
for (const [name, city] of [['Lan', 'Hue'], ['Minh', 'Hanoi'], ['Hoa', 'Hue']]) {
  getOrInsert(byCity, city, []).push(name);
}
console.log(byCity);
