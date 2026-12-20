console.log('5 > 3:', 5 > 3);   // true
console.log('5 < 3:', 5 < 3);   // false
console.log('5 >= 5:', 5 >= 5);  // true
console.log('3 <= 2:', 3 <= 2);  // false

console.log("'5' === 5:", '5' === 5);       // false
console.log('5 === 5:', 5 === 5);         // true
console.log('null === undefined:', null === undefined);  // false

console.log("0 == '':", 0 == '');  // true — không nên dùng ==

console.log('true && false:', true && false);  // false
console.log('true || false:', true || false);  // true
console.log('!true:', !true);  // false

console.log('Boolean(0):', Boolean(0));      // false
console.log("Boolean(''):", Boolean(''));     // false
console.log('Boolean(null):', Boolean(null));   // false
console.log('Boolean(undefined):', Boolean(undefined)); // false
console.log('Boolean(NaN):', Boolean(NaN));    // false

console.log('0 || 10:', 0 || 10);   // 10
console.log('0 ?? 10:', 0 ?? 10);   // 0
console.log("'' || 'x':", '' || 'x'); // x
console.log("'' ?? 'x':", '' ?? 'x'); // (chuỗi rỗng)

console.log("Number(''):", Number(''));   // 0
console.log('Number.isNaN(NaN):', Number.isNaN(NaN)); // true
