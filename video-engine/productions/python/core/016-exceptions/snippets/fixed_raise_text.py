def set_age(age):
    if age < 0:
        raise ValueError("tuổi không được âm")
    return age


print(set_age(5))
