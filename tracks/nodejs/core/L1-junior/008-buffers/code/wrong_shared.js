const original = Buffer.from("abc");
const part = original.subarray(0, 1);
part[0] = 122;
console.log(original.toString());
