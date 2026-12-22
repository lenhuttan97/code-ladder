import { toFilePath } from "./static-server.js";

const paths = ["/", "/a/b.css", "/../x", "/..%2f..%2fetc/passwd"];
console.log(...paths.map((path) => toFilePath("public", path) !== null));
