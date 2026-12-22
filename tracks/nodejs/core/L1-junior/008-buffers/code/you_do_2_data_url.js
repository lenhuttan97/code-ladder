const content = Buffer.from("<svg/>");
console.log(`data:image/svg+xml;base64,${content.toString("base64")}`);
