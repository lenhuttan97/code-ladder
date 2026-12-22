class Stack {
  #items = [];

  push(item) {
    this.#items.push(item);
  }

  pop() {
    return this.#items.pop();
  }

  get size() {
    return this.#items.length;
  }
}

const stack = new Stack();
stack.push('a');
stack.push('b');
console.log(stack.pop(), stack.size, Object.keys(stack));
