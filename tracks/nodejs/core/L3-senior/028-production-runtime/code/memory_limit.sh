show='console.log(Math.round(require("node:v8").getHeapStatistics().heap_size_limit / 1024 / 1024 / 50) * 50)'
echo "with --max-old-space-size=512, limit is about $(node --max-old-space-size=512 -e "$show") MB"
echo "same with NODE_OPTIONS: $(NODE_OPTIONS=--max-old-space-size=512 node -e "$show") MB"
