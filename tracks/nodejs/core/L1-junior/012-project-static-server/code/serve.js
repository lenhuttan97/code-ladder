import { join } from "node:path";
import { createStaticServer } from "./static-server.js";

const port = Number(process.env.PORT ?? 3000);
const root = join(import.meta.dirname, "public");
createStaticServer(root).listen(port, () => console.log(`http://localhost:${port}`));
