/** Exercise 1: a view that cannot be changed, also deep inside. */
export function readOnly(target) {
  const refuse = () => { throw new TypeError('this object is read-only'); };
  return new Proxy(target, {
    get(object, key, receiver) {
      const value = Reflect.get(object, key, receiver);
      return typeof value === 'object' && value !== null ? readOnly(value) : value;
    },
    set: refuse,
    deleteProperty: refuse,
    defineProperty: refuse,
  });
}

/** Exercise 2: call onChange with the path of every change. */
export function observe(target, onChange, path = []) {
  return new Proxy(target, {
    get(object, key, receiver) {
      const value = Reflect.get(object, key, receiver);
      const isPlain = typeof value === 'object' && value !== null;
      return isPlain ? observe(value, onChange, [...path, key]) : value;
    },
    set(object, key, value, receiver) {
      const done = Reflect.set(object, key, value, receiver);
      onChange([...path, key].join('.'), value);
      return done;
    },
  });
}

/** Exercise 3: a class whose objects work in for...of and in template strings. */
export class Playlist {
  #songs = [];

  add(song) {
    this.#songs.push(song);
    return this;
  }

  *[Symbol.iterator]() {
    yield* this.#songs;
  }

  get [Symbol.toStringTag]() {
    return `Playlist(${this.#songs.length})`;
  }
}
