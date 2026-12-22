folder="$(mktemp -d)"
trap 'rm -rf "$folder"' EXIT
python3 -c "from sample_images import make_samples; make_samples('$folder', 6, 64)"
echo "not an image" > "$folder/broken.ppm"
python3 resize_folder.py "$folder" "$folder/small"
echo "exit code $?"
ls "$folder/small" | wc -l
