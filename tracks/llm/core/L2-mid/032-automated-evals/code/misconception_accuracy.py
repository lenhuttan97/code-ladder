from graders import agreement, kappa

human = ["pass"] * 18 + ["fail"] * 2
always_pass = ["pass"] * 20
print(f"khớp {agreement(always_pass, human):.2f}, kappa {kappa(always_pass, human):.2f}")
print("số ca sai mà bộ chấm này bắt được: 0 trên", human.count("fail"))
