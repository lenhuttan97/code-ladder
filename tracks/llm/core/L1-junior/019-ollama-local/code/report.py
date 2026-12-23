import json

data = json.load(open("measured.json", encoding="utf-8"))
print(f"Đo ngày {data['measured_on']}, {data['machine']}, {data['model']}")
print(f"{data['eval_count']} token ra, {data['tokens_per_second']} token/giây, stream {data['stream_lines']} dòng")
print("\n".join(data["ollama_ps"]))
for name in ("num_ctx_512", "num_ctx_8192"):
    run = data[name]
    print(f"{name}: mô hình đọc {run['prompt_tokens']} token, trả được mã bí mật: {run['found_code']}")
print("Lỗi khi sai tên:", data["missing_model_error"])
