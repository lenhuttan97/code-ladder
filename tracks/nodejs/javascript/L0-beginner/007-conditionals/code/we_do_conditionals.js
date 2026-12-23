let hour = 14;
let greeting;
if (hour < 12) {
  greeting = "buổi sáng";
} else if (hour < 18) {
  greeting = "buổi chiều";
} else {
  greeting = "buổi tối";
}
console.log(greeting);
