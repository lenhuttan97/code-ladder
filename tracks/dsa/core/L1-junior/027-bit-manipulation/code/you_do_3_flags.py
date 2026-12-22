READ, WRITE, RUN = 4, 2, 1


def has(permissions, flag):
    return (permissions & flag) != 0


def grant(permissions, flag):
    return permissions | flag


def revoke(permissions, flag):
    return permissions & ~flag


permissions = grant(5, WRITE)
print(permissions)
permissions = revoke(permissions, RUN)
print(permissions)
print(has(permissions, READ))
