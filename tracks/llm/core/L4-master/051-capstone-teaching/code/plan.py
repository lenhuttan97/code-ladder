# module: check a teaching plan before using it on a real learner
PLAN = {
    "audience": "người biết Python cơ bản, chưa gọi API mô hình nào",
    "goal": "vẽ lại vòng lặp agent và chỉ ra ai là người chạy công cụ",
    "new_terms": ["công cụ", "vòng lặp", "giới hạn bước"],
    "prediction": "Sau khi biết vở hết, bạn nghĩ mô hình sẽ làm gì?",
    "learner_does": "thêm mặt hàng thước vào STOCK rồi đoán các bước trước khi chạy",
    "check": "Nếu mô hình đòi xóa file, chương trình của bạn làm gì?",
}
REQUIRED = ["audience", "goal", "new_terms", "prediction", "learner_does", "check"]
VAGUE = ["hiểu", "nắm được", "biết về"]


def review(plan):
    """Problems a reader can fix before the lesson."""
    found = [f"missing {key}" for key in REQUIRED if not plan.get(key)]
    if any(word in plan.get("goal", "") for word in VAGUE):
        found.append("goal cannot be observed")
    if len(plan.get("new_terms", [])) > 4:
        found.append("more than 4 new terms")
    return found
