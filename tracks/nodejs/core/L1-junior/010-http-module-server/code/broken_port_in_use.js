import { once } from "node:events";
import { createServer } from "node:http";

const first = createServer().listen(0);
await once(first, "listening");
createServer().listen(first.address().port);
