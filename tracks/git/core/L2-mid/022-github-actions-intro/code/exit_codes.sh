for code in 0 1; do
    status=0
    bash -e -c "echo test; exit $code; echo not reached" || status=$?
    echo "exit code $status: $([[ $status -eq 0 ]] && echo green || echo red)"
done
