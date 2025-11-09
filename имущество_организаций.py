print("введите январь")
jan = int(input())
print("введите февраль")
feb = int(input())
print("введите март")
mar = int(input())
print("введите апрель")
apr = int(input())
print("введите май")
may = int(input())
print("введите июнь")
jun = int(input())
print("введите июль")
jul = int(input())
print("введите август")
aug = int(input())
print("введите сентябрь")
sep = int(input())
print("введите октябрь")
oct = int(input())
print("введите ноябрь")
nov = int(input())
print("введите декабрь")
dec = int(input())
print("введите последний месяц")
jan1 = int(input())

# тут я вывожу все для проверки
monthly_values = [jan, feb, mar, apr, may, jun, jul, aug, sep, oct, nov, dec, jan1]
print("Все значения:", monthly_values)
print("введите ставку, например 0.02")
percent = float(input())

sred1kv=(jan+feb+mar+apr)/4
sredpol=(jan+feb+mar+apr+may+jun+jul)/7
sred9mo=(jan+feb+mar+apr+may+jun+jul+aug+sep+oct)/10
sredyea=sum(monthly_values)/13

print("средняя цена за 1 кварта",sred1kv)
print("средняя цена за 1 полугд",sredpol)
print("средняя цена за 1 9меся_",sred9mo)
print("средняя цена за 1 год___",sredyea)
print("===================================")

nal1kv=sred1kv*percent
nalpol=sredpol*percent
nal9m0=sred9mo*percent
nalyea=sredyea*percent

print("аванс 1 квартал_________",nal1kv)
print("аванс 1 полугод_________",nalpol)
print("аванс 1 9месяце_________",nal9m0)
print("аванс 1 год_____________",nalyea)
print("====================================")

summa_kv = nal1kv  
summa_pol = nalpol - nal1kv  
summa_9mo = nal9m0 - nalpol  
summa_year = nalyea - nal9m0  

print("сумма к уплате 1 квартал:", summa_kv)
print("сумма к уплате полугодие:", summa_pol)
print("сумма к уплате 9 месяцев:", summa_9mo)
print("сумма к уплате год______:", summa_year)
