exports.ready = false;
const b = require('./b.cjs');
exports.ready = true;
exports.whatBSaw = b.sawA;
