# module: builds a history where one commit breaks the total
build_history() {
    new_repo shop
    save "Add total" total.sh 'price=$1\nquantity=$2\necho $((price * quantity))'
    printf '[[ "$(bash total.sh 100 3)" == 300 ]]\n' > test.sh
    save "Add test"
    for n in 1 2 3; do save "Update notes $n" notes.txt "ghi chú $n"; done
    save "Round prices" total.sh 'price=$(($1 / 7 * 7))\nquantity=$2\necho $((price * quantity))'
    for n in 4 5 6 7; do save "Update notes $n" notes.txt "ghi chú $n"; done
}
