from chunking import chunks_for
from evaluate import position, ranked_chunks

question = "Trong lúc chờ sửa có máy để xài không?"
fragment = "được mượn máy trong lúc chờ"
for strategy in ["theo mục", "mục, bỏ tiêu đề"]:
    ranked = ranked_chunks(question, chunks_for(strategy))
    print(f"{strategy}: vị trí {position(ranked, 'warranty.md', fragment)}")
