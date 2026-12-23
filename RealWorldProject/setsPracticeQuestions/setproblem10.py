#unique identify

set1={1,2,3,4,5}
set2={1,2,6,7,8}
set3={1,2,4}

all = set1 | set2 | set3
common = set1 & set2 & set3

print("unique:", all)
print("common for all:",common)