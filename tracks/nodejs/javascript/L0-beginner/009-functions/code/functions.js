function greet(name) {
  console.log("Xin chào, " + name);
}
greet("Lan");

function add(a, b) {
  return a + b;
}
console.log(add(2, 3));

function textLength(s) {
  return s.length;
}
console.log(textLength("tôi yêu javascript"));

function greetDefault(name = "bạn") {
  console.log("Xin chào, " + name);
}
greetDefault();
greetDefault("Lan");

const multiply = (a, b) => a * b;
console.log(multiply(3, 4));

const shout = (sentence) => sentence.toUpperCase();
console.log(shout("toi"));

console.log(add);
