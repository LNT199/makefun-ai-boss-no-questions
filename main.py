ENTRY = "'Lifetime refunds, no questions asked.' Your support agent invented that policy for 37 customers before lunch — hire me, I check the policy before I quote it."

print(ENTRY)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(ENTRY)
except OSError:
    pass
