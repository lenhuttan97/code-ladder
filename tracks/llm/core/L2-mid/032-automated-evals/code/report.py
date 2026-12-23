from graders import HUMAN, agreement, confusion, kappa, load_replies, verdicts

run = load_replies()
print(f"{len(HUMAN)} ca, người chấm pass {HUMAN.count('pass')}; mô hình chấm {run['model']}, ghi ngày {run['recorded']}")
print(f"{'bộ chấm':8} khớp  kappa  pass_sai  fail_sai  không_đọc_được")
for name in ["code", *run["replies"]]:
    grader = verdicts(name)
    errors = confusion(grader)
    print(f"{name:8} {agreement(grader):.2f}  {kappa(grader):5.2f}  {errors['false_pass']:>8}"
          f"  {errors['false_fail']:>8}  {errors['unreadable']:>14}")
