const waiting = ["An", "Bình"];
waiting.push("Chi");
console.log("Số người:", waiting.length);

const served = waiting.shift();
console.log("Phục vụ:", served);

waiting[0] = "Bảo";
console.log(waiting);
console.log("Người cuối:", waiting.at(-1));
console.log("Vị trí 9:", waiting[9]);

let position = 1;
for (const name of waiting) {
  console.log(`${position}. ${name}`);
  position++;
}
