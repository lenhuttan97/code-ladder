code="Promise.resolve().then(() => console.log('promise')); process.nextTick(() => console.log('nextTick'));"
echo "CommonJS:"; node --input-type=commonjs -e "$code"
echo "ES module:"; node --input-type=module -e "$code"
