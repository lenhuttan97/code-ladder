// module: solutions for the exercises
export function parseAge(text) {
  const age = Number(text);
  if (text.trim() === '' || !Number.isInteger(age) || age < 0) {
    throw new RangeError(`not a valid age: "${text}"`);
  }
  return age;
}

export function tryAll(actions) {
  const errors = [];
  for (const action of actions) {
    try {
      return action();
    } catch (error) {
      errors.push(error);
    }
  }
  throw new AggregateError(errors, 'every action failed');
}

export function withResource(open, use) {
  const resource = open();
  try {
    return use(resource);
  } finally {
    resource.close();
  }
}
