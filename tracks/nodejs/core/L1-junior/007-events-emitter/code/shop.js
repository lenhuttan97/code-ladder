import { EventEmitter } from "node:events";

class Shop extends EventEmitter {
  #stock = new Map([["bút", 2]]);

  buy(product) {
    const left = this.#stock.get(product) ?? 0;
    if (left === 0) {
      this.emit("error", new Error(`Hết hàng: ${product}`));
      return;
    }
    this.#stock.set(product, left - 1);
    this.emit("sold", { product, left: left - 1 });
  }
}

const shop = new Shop();
shop.on("sold", ({ product }) => console.log("Email: cảm ơn bạn đã mua", product));
shop.on("sold", ({ product, left }) => console.log("Kho:", product, "còn", left));
shop.once("sold", () => console.log("Đơn đầu tiên trong ngày!"));
shop.on("error", (error) => console.log("Cảnh báo:", error.message));

shop.buy("bút");
shop.buy("bút");
shop.buy("bút");
