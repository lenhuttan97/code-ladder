cp -r project /tmp/demo-$$ && cd /tmp/demo-$$
export UV_NO_PROGRESS=1
echo '$ uv sync'
uv sync 2> /tmp/log-$$ && grep -oE '^ \+ (wordcount-demo|pytest)==[^ ]+' /tmp/log-$$
echo '$ uv run wordcount poem.txt -n 2'
echo 'mưa rơi mưa rơi mưa' > poem.txt
uv run -q wordcount poem.txt -n 2
echo '$ uv run wordcount missing.txt; echo $?'
uv run -q wordcount missing.txt 2>&1; echo $?
echo '$ uv run pytest'
uv run -q pytest | tail -1 | sed -E 's/ in [0-9.]+s//'
rm -rf /tmp/demo-$$ /tmp/log-$$
