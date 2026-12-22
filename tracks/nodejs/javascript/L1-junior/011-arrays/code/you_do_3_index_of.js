function indexOf(items, value) {
  for (let i = 0; i < items.length; i++) {
    if (items[i] === value) {
      return i;
    }
  }
  return -1;
}

console.log(indexOf(["a", "b", "a"], "a"));
console.log(indexOf(["a", "b", "a"], "z"));
