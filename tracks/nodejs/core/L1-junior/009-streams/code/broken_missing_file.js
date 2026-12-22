import { createReadStream } from "node:fs";

const stream = createReadStream("khong-co.txt");
stream.on("data", (chunk) => console.log(chunk.length));
