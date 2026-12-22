class ValidationError extends Error {
  constructor(field, message) {
    super(message);
    this.name = 'ValidationError';
    this.field = field;
  }
}

function register({ email, age }) {
  if (!email?.includes('@')) {
    throw new ValidationError('email', 'email is not valid');
  }
  if (age < 18) {
    throw new ValidationError('age', 'must be at least 18');
  }
  return `welcome ${email}`;
}

for (const form of [{ email: 'lan@example.com', age: 20 }, { email: 'lan', age: 20 }, undefined]) {
  try {
    console.log(register(form));
  } catch (error) {
    if (!(error instanceof ValidationError)) {
      console.log('a bug, not a form error:', error.name);
      continue;
    }
    console.log(`show next to "${error.field}": ${error.message}`);
  }
}
