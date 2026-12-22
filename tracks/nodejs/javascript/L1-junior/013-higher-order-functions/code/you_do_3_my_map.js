function myMap(items, change) {
  const result = [];
  for (const item of items) {
    result.push(change(item));
  }
  return result;
}

console.log(myMap([1, 2, 3], (n) => n * 10));
