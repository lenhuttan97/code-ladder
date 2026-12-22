export class RecentCache {
  #limit;
  #items = new Map();

  constructor(limit) {
    this.#limit = limit;
  }

  get(key) {
    if (!this.#items.has(key)) return undefined;
    const value = this.#items.get(key);
    this.#items.delete(key);
    this.#items.set(key, value);
    return value;
  }

  set(key, value) {
    this.#items.delete(key);
    this.#items.set(key, value);
    if (this.#items.size > this.#limit) this.#items.delete(this.#items.keys().next().value);
  }

  get size() {
    return this.#items.size;
  }
}

const cache = new RecentCache(2);
cache.set('a', 1);
cache.set('b', 2);
cache.get('a');
cache.set('c', 3);
console.log(cache.get('a'), cache.get('b'), cache.get('c'), cache.size);
