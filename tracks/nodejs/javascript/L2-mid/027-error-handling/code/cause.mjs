function loadProfile(text) {
  try {
    return JSON.parse(text);
  } catch (error) {
    throw new Error('cannot load the profile of user 7', { cause: error });
  }
}

try {
  loadProfile('not json');
} catch (error) {
  console.log(error.message);
  console.log('because:', error.cause.name);
}
