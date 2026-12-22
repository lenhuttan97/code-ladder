function chainLength(value) {
  let steps = 0;
  let current = Object.getPrototypeOf(value);
  while (current !== null) {
    steps += 1;
    current = Object.getPrototypeOf(current);
  }
  return steps;
}

console.log(chainLength({}), chainLength([]), chainLength(Object.create(null)));
