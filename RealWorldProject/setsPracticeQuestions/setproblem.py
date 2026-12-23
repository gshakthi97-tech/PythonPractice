#identify missing emp_id

source={1, 2, 3, 4, 5, 6, 7, 8}
target = {1, 2,3, 4,7,8}

missing = source - target

print("missing emp_ids are:", missing)