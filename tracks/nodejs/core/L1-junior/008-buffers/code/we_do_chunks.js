const bytes = Buffer.from("trà đá", "utf8");
const chunks = [];
for (let i = 0; i < bytes.length; i += 3) {
  chunks.push(bytes.subarray(i, i + 3));
}
console.log(chunks);

const wrong = chunks.map((chunk) => chunk.toString("utf8")).join("");
const right = Buffer.concat(chunks).toString("utf8");
console.log(wrong === "trà đá", right);
console.log("Số ký tự hỏng:", wrong.split("\uFFFD").length - 1);
