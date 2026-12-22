from depth_and_diameter import diameter, max_depth, tree

root = tree((1, (2, (3, (4, 5, None), None), (6, (7, 8, None), None)), None))
print("Tại gốc:", max_depth(root.left) + max_depth(root.right))
print("Đúng:", diameter(root))
