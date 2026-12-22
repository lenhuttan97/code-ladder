source "$(dirname "$0")/lib.sh"
mkdir ssh
ssh-keygen -q -t ecdsa -b 384 -C lan@example.com -N "" -f ssh/id_ecdsa
run ls ssh
echo "# loại khóa trong id_ecdsa.pub:"
cut -d' ' -f1,3 ssh/id_ecdsa.pub
