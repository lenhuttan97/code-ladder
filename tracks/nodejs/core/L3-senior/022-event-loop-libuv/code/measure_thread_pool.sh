echo "1 job:                $(node samples/hash.mjs 1) ms"
echo "4 jobs:               $(node samples/hash.mjs 4) ms"
echo "8 jobs:               $(node samples/hash.mjs 8) ms"
echo "8 jobs, 8 threads:    $(UV_THREADPOOL_SIZE=8 node samples/hash.mjs 8) ms"
