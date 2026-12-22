import { EventEmitter } from "node:events";

class Download extends EventEmitter {
  start() {
    for (const percent of [30, 60, 100]) {
      this.emit("progress", percent);
    }
    this.emit("done");
  }
}

const download = new Download();
const show = (percent) => {
  console.log(`${percent}%`);
  if (percent > 50) download.off("progress", show);
};
download.on("progress", show);
download.on("done", () => console.log("Xong, còn", download.listenerCount("progress"), "người nghe"));
download.start();
