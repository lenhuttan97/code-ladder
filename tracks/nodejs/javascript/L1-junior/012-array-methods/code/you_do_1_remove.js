function without(items, value) {
  const index = items.indexOf(value);
  return index === -1 ? items.slice() : items.toSpliced(index, 1);
}

console.log(without(["a", "b", "a"], "a"));
