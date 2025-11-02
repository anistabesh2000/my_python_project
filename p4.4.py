
fname=input("Enter mailbox file name:")
try:
    fhand=open(fname, encoding='utf-8')
except Exception:
    print("cannot open file:",fname)
    raise SystemExit
counts=dict()
for line in fhand:
    line=line.rstrip()
    if not line.startswith("From"):
        continue
    parts=line.split()
    if len(parts)<2:
        continue
    email=parts[1]
    if "@" not in email:
        continue
    domain=email.split("@")[1]
    counts[domain]=counts.get(domain,0)+1
fhand.close()
domain_counts=[(count,domain)for domain,count in counts.items()] #ساختن یک لیست جدید از دیکشنری
domain_counts.sort(reverse=True)
print("Top 5 domains:")
for count, domadomain in domain_counts[:5]:
    print(domain,count)
