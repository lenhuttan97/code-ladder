/** Exercise 1: remember results of a pure function with one argument. */
export function memoize(fn) {
  const cache = new Map();
  return (key) => {
    if (!cache.has(key)) cache.set(key, fn(key));
    return cache.get(key);
  };
}

/** Exercise 2: a pure step for every action; the history costs nothing extra. */
export function counterReducer(state, action) {
  switch (action.type) {
    case 'add': return { ...state, count: state.count + action.amount };
    case 'reset': return { ...state, count: 0 };
    default: return state;
  }
}

export const replay = (actions, start = { count: 0 }) =>
  actions.reduce((states, action) => [...states, counterReducer(states.at(-1), action)], [start]);

/** Exercise 3: change a value deep inside, copy only the path to it. */
export function setIn(object, [key, ...rest], value) {
  const copy = Array.isArray(object) ? [...object] : { ...object };
  copy[key] = rest.length === 0 ? value : setIn(object?.[key] ?? {}, rest, value);
  return copy;
}
