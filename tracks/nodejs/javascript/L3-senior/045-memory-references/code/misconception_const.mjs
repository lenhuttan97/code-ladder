const settings = { theme: 'light' };
settings.theme = 'dark';
console.log(settings.theme);

const frozen = Object.freeze({ theme: 'light', font: { size: 14 } });
try {
  frozen.theme = 'dark';
} catch (error) {
  console.log(error.name);
}
frozen.font.size = 99;
console.log(frozen);
