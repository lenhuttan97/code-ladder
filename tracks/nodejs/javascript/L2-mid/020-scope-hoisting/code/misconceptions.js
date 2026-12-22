for (var i = 0; i < 2; i += 1) {
  var message = `step ${i}`;
}
console.log('var leaks out of the block:', i, message);

const name = 'Lan';
function show() {
  try {
    console.log(name);
  } catch (error) {
    console.log(`${error.name}: ${error.message}`);
  }
  const unused = name;
  return unused;
}
show();

function broken() {
  try {
    console.log(name);
    let name = 'Minh';
    return name;
  } catch (error) {
    console.log(`${error.name}: ${error.message}`);
  }
}
broken();

function forgotDeclaration() {
  counter = 1;
}
forgotDeclaration();
console.log('became global:', globalThis.counter);
