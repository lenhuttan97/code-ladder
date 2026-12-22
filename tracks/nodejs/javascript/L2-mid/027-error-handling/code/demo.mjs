function readSettings(text) {
  try {
    const settings = JSON.parse(text);
    console.log('parsed');
    return settings;
  } catch (error) {
    console.log(`${error.name} caught, using defaults`);
    return { theme: 'light' };
  } finally {
    console.log('finished reading');
  }
}

console.log(readSettings('{"theme":"dark"}'));
console.log(readSettings('{theme}'));
