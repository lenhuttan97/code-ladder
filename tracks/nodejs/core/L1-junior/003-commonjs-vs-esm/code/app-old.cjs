const { basename } = require("node:path");

const TAX_PERCENT = 8;
function addTax(price) {
  return price + (price * TAX_PERCENT) / 100;
}
module.exports = { addTax };

if (require.main === module) {
  console.log(addTax(100000), basename(__filename));
}
