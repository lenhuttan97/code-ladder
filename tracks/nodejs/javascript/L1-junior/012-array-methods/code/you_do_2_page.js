function page(items, number, size) {
  const start = (number - 1) * size;
  return items.slice(start, start + size);
}

const items = [1, 2, 3, 4, 5, 6, 7];
console.log(page(items, 1, 3));
console.log(page(items, 3, 3));
console.log(page(items, 4, 3));
