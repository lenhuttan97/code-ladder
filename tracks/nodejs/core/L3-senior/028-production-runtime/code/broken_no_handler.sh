# The shell reports 128 + 15 when SIGTERM kills a process that does not handle it.
node -e 'setInterval(() => {}, 1000)' &
sleep 0.3
kill -TERM $!
wait $! 2> /dev/null
echo "exit code $?"
exit 1
