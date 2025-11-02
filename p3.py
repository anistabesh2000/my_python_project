d={"a":10,"b":1,"c":22} #ebteda yek dictinari sakhtam ke shamel key:valuee
tmp=[] #yek list khali sakhtim k mokhag=faf temporary
for k,v in d.items(): #d.items یک لیست از تاپل ها میسازه [("a",10),("b",1)]و هر تاپل شامل key و value برو سراع هر جفت تاپل ها هرجا کلید داری k بزار و هرجا مقدار داری v . بنابر این هر بار حلقه احرا می شود k="a,v=10
    tmp.append((v,k)) #اینجا بر غکس معمول ما تادل ساختیم جای کیلد و ولیو عوض کردیم (10,"a")
    #وقتی بخواهیم لیست تاپل هارپ sorte()مرتب کنیو پایتون بر اساس اولین عنتصر عر الدب مرتب می کته.میخوایم بر اساس value مرتب بشه ن بر اساس کلید.
tmp_sorted=sorted(tmp,reverse=True)
for v, k in tmp_sorted[:10]:
    print(k,v)   
