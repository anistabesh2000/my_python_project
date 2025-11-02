fname=input("Enter mailbox filename:")#از کاربر اسم فایل را می گیرد برتامه را تعاملی می کند و به جای هرد کد کردن نان فایل ارحاره می دهد هر فایلmboxرابدعی
try:
     fhand=open(fname,encoding="utf_8")
except Exception:
  print("cannot open file:",fname)
  raise SystemExit
counts=dict()#یک دیکشنری خالی برای  نکهداری شمارنده ها ساختیم
for line in fhand:
    line=line.rstrip()
    if not line.startswith("From"):
        continue
    parts=line
