mini="$PWD/mini_git.py"
source ./lib.sh
mkdir shop && cd shop
python3 "$mini" init
printf 'tea\n' > menu.txt
python3 "$mini" commit "add menu" > /dev/null
mkdir docs && printf '8-17\n' > docs/hours.txt
python3 "$mini" commit "add hours" > /dev/null

echo "mini git:"
python3 "$mini" log | cut -d' ' -f2-
echo "real git:"
git log --format=%s --stat
git fsck && echo "fsck finds no problem"
