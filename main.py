import os
line="I die at 11:47 every night, right at your final boss, because your smart fridge starts streaming its cooking show then and it has seniority."
print(line, flush=True)
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(line + "\n")
