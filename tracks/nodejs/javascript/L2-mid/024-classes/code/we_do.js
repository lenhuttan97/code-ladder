class Counter {
  #count = 0;

  increase() {
    this.#count += 1;
    return this;
  }

  get value() {
    return this.#count;
  }
}

const counter = new Counter();
counter.increase().increase();
console.log(counter.value);
