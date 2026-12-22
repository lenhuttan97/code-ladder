timeout -s KILL 2 python3 samples/nested.py > /dev/null 2>&1 && exit
echo "no answer after 2 seconds, killed from outside"
exit 1
