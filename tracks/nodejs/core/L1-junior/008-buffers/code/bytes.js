const text = "trà";
const bytes = Buffer.from(text, "utf8");
console.log(bytes);
console.log("ký tự:", text.length, "byte:", bytes.length);

console.log("hex:", bytes.toString("hex"));
console.log("base64:", bytes.toString("base64"));
console.log("về lại:", Buffer.from("dHLDoA==", "base64").toString("utf8"));

const pngSignature = Buffer.from("89504e470d0a1a0a", "hex");
const file = Buffer.concat([pngSignature, Buffer.from("...")]);
console.log("Là PNG:", file.subarray(0, 8).equals(pngSignature));
