const SIGNATURES = {
  png: Buffer.from("89504e470d0a1a0a", "hex"),
  jpeg: Buffer.from("ffd8ff", "hex"),
};

function detect(buffer) {
  for (const [type, signature] of Object.entries(SIGNATURES)) {
    if (buffer.subarray(0, signature.length).equals(signature)) {
      return type;
    }
  }
  return "unknown";
}

console.log(
  detect(Buffer.concat([SIGNATURES.png, Buffer.from("x")])),
  detect(Buffer.from("ffd8ffe0", "hex")),
  detect(Buffer.from("xin chào")),
);
