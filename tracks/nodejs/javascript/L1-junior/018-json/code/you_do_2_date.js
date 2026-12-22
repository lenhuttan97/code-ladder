const loaded = JSON.parse(JSON.stringify({ at: new Date(0) }));
console.log(typeof loaded.at);
console.log(new Date(loaded.at).getUTCFullYear());
