with open("cv.txt", "r", encoding="utf-8") as f:
    cv = f.read().lower()

with open("job.txt", "r", encoding="utf-8") as f:
    job = f.read().lower()

keywords = [
    "python","java","c#","sql","api","sap",
    "cloud","docker","linux","javascript",
    "git","agile","teamwork"
]

matched = []
missing = []

for word in keywords:
    if word in cv and word in job:
        matched.append(word)
    elif word in job and word not in cv:
        missing.append(word)

score = int((len(matched)/len(keywords))*100)

print("=== Resume Match Report ===")
print("Match Score:", score,"%")

print("\nMatched Skills:")
for x in matched:
    print("-", x)

print("\nMissing Skills:")
for x in missing:
    print("-", x)