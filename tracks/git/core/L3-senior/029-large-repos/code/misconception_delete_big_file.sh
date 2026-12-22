source ./repo.inc
git init -q shop && cd shop
head -c 2000000 /dev/urandom > video.mp4
git add . && git commit -q -m "Add video"
git rm -q video.mp4 && git commit -q -m "Remove video"
echo "working folder: $(ls | wc -l) files, .git: about $(( $(du -sk .git | cut -f1) / 1000 )) MB"
