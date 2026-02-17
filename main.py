import random

print ('hello carl')

name ='petras'

print (name)

num = 12
print (num)
num = 15
print (num)

is_it_tasty=True

rnd_num= random.randint (1,10)
print(rnd_num)

print('# ####### uzd. 1 #########')
# Sukurkite 4 kintamuosius, kurie saugotų jūsų vardą, pavardę, gimimo metus ir šiuos metus (nebūtinai tikrus).
# Parašykite kodą, kuris pagal gimimo metus paskaičiuotų jūsų amžių ir naudodamas vardo ir pavardės kintamuosius atspausdintų tokį sakinį :
# "Aš esu Vardenis Pavardenis. Man yra XX metai(ų)".

name = 'Paulius'
surname= 'Petrauskas'
birth_year = 1995
current_year = 2026
# print(' My name is ' + name + surname + ' and I am ' + str(current_year - birth_year) + ' years old ')
print(f"My name is {name} {surname} and I am {current_year - birth_year} years old")

print('My name is ' + name +' ' + surname + ' and I am ' + str(current_year - birth_year) + ' years old ')

print('# ====uzd.2 ======')
# Sukurkite du kintamuosius ir naudodamiesi funkcija random.randint(x,x)
# jiems priskirkite atsitiktines reikšmes nuo 0 iki 4. Didesnę reikšmę padalinkite iš mažesnės.
# Atspausdinkite rezultatą jį suapvalinę iki 2 skaičių po kablelio.

rnd_num1 = random.randint(0,4)
rnd_num2 = random.randint(0,4)

print(rnd_num1)
print(rnd_num2)

if rnd_num1 == 0 or rnd_num2 == 0:
    print('division by zero is not possible')
else:
    if rnd_num1 > rnd_num2:
        print (round(rnd_num1 / rnd_num2, 2))
    else:
     print (round(rnd_num2 / rnd_num1, 2))

# if rnd_num1 == 0 or rnd_num2 == 0:
#     print("division by zero is not allowed!")
# else:
#     if rnd_num1 > rnd_num2:
#         print(rnd_num1 / rnd_num2)
#     else:
#         print(rnd_num2 / rnd_num1)

print('===== uzd. 3 =====')

# Sukurkite tris kintamuosius ir naudodamiesi funkcija random.randint(x,x)
# jiems priskirkite atsitiktines reikšmes nuo 0 iki 25.
# Raskite ir atspausdinkite kintąmąjį turintį vidurinę reikšmę.

rnd_num1 = random.randint(0,25)
rnd_num2 = random.randint(0,25)
rnd_num3 = random.randint(0,25)

print(rnd_num1)
print(rnd_num2)
print(rnd_num3)
x = (rnd_num1,rnd_num2,rnd_num3)

avg = sum(x) / len (x)
print(avg)

# a = random.randint(0,25)
# b = random.randint(0,25)
# c = random.randint(0,25)
# print("a =", a, "b =", b, "c =", c)
# if (a >= b and a <= c) or (a >= c and a <= a):
#     vidurinis = a
# elif (b >= a and b <= c) or (b >= c and b <= a):
#     vidurinis = b
# else:
#     vidurinis = c
# print("vidurine reiksme:", vidurinis)

print ('==== uzd. 4 =====')
# Įvedami skaičiai - a, b, c –kraštinių ilgiai, trys kintamieji (naudokite ​random.randint(x,x)​ funkciją nuo 1 iki 10).
# Parašykite Python programą, kuri nustatytų, ar galima sudaryti trikampį ir atsakymą atspausdintų.

a = random.randint(1,10)
b = random.randint(1,10)
c = random.randint(1,10)

print(a)
print(b)
print(c)

my_list=list([a,b,c])
print(my_list)

if (a + b > c) and (a + c > b) and (b + c > a):
   print('possible to make triangle')
else:
   print('impossible to make triangle')

print ('==== uzd. 5 ====')
# Sukurkite keturis kintamuosius ir ​random.randint(x,x)​ funkcija sugeneruokite jiems reikšmes nuo 0 iki 2.
# Suskaičiuokite kiek yra nulių, vienetų ir dvejetų.(sprendimui masyvo nenaudoti).

a = random.randint(0,2)
b = random.randint(0,2)
c = random.randint(0,2)
d = random.randint(0,2)

print('random.org:', a,b,c,d)
print(a)
print(b)
print(c)
print(d)

my_list=list([a,b,c,d])
print('random.org:', my_list)

numbers = {
    0: my_list.count(0),
    1: my_list.count(1),
    2: my_list.count(2)
}
print ('random.org count:', numbers)

print('==== uzd. 6 ====')
# Naudokite funkcija random.randint(x,x). Sukurkite ir atspausdinkite 3 skaičius nuo -10 iki 10.
# Skaičiai mažesni už 0 turi būti  laužtiniuose skliaustuose [], 0 -  (), didesni už 0 {}.   [-4],  (0)

a = random.randint(-10,10)
b = random.randint(-10,10)
c = random.randint(-10,10)

print('random.org:' ,a,b,c)

def result(number):
    if number < 0:
        return f'[{number}]'
    elif number == 0:
        return f'({number})'
    else:
        return f'{{{number}}}'

print (result(a), result(b), result(c))

print ('===== uzd.7 ====')

# Įmonė parduoda žvakes po 1 EUR. Perkant daugiau kaip 1000 vienetų taikoma 3 % nuolaida, daugiau kaip 2000 vienetų- 4 % nuolaida.
# Parašykite programą, kuri skaičiuos žvakių kainą ir atspausdintų atsakymą kiek žvakių ir kokia kaina perkama.
# Žvakių kiekį generuokite ​random.randint(x,x)​ funkcija nuo 5 iki 3000.

quantitative = random.randint(5,3000)
price = 1
amount = quantitative * price

if quantitative > 2000:
    discount = 0.04
elif quantitative > 1000:
    discount = 0.03
else:
    discount = 0

final_amount = amount * (1 - discount)

print("buying amount:", quantitative)
print("price without discount:", amount, "EUR")
print("discount:", discount * 100, "%")
print("final amount:", round(final_amount, 2), "EUR")


print('===uzd.8====')

# Naudokite funkcija random.randint(x,x). Sukurkite tris kintamuosius su atsitiktinėm reikšmėm nuo 0 iki 100.
# Paskaičiuokite jų aritmetinį vidurkį. Ir aritmetinį vidurkį atmetus tas reikšmes, kurios yra mažesnės nei 10 arba didesnės nei 90.
# Abu vidurkius atspausdinkite. Rezultatus apvalinkite iki sveiko skaičiaus.

a = random.randint(0,100)
b = random.randint(0,100)
c = random.randint(0,100)

print('random.org:',a,b,c)

average=(a + b + c)/3
print(average)

numbers = [a, b, c]
applicable = [x for x in numbers if 10 <= x <= 90]

if len(applicable) > 0:
    avg_filtrated = sum(applicable) / len(applicable)
else:
    avg_filtrated = 0

print("arithmetical avg:", round(average))
print("filtrated avg:", round(avg_filtrated))

print('=== 9 uzd. ====')

# Padarykite skaitmeninį laikrodį, rodantį valandas, minutes ir sekundes. Valandom, minutėm ir sekundėm sugeneruoti panaudokite funkciją random.randint(x,x).
# Sugeneruokite skaičių nuo 0 iki 300. Tai papildomos sekundės. Skaičių pridėkite prie jau sugeneruoto laiko.
# Atspausdinkite laikrodį prieš ir po sekundžių pridėjimo ir pridedamų sekundžių skaičių.

git config --global user.name "paulpet95"
git config --global user.email "pitraus@yahoo.com"