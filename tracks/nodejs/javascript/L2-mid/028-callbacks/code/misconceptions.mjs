const later = (value, callback) => setTimeout(() => callback(null, value), 5);

function getPrice() {
  let price;
  later(30000, (error, value) => {
    price = value;
  });
  return price;
}
console.log('returned too early:', getPrice());

function check(age, callback) {
  if (age < 18) {
    callback(new Error('too young'));
  }
  callback(null, 'welcome');
}
check(10, (error, message) => console.log('called:', error?.message, message));

function sayHi() {
  return 'hi';
}
try {
  setTimeout(sayHi(), 0);
} catch (error) {
  console.log(`${error.name}: ${error.message.split('\n')[0]}`);
}
