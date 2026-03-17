# 26.for dövrüsü ilə listin hər elementini çap et.
fruits=["Apple", "Banana", "Pineapple", "Melon", "grape"]
for i in fruits:
    print(i)



# 27.range(len()) istifadə edərək indeks nömrəsi ilə listə daxil ol.
fruits=["Apple", "Banana", "Pineapple", "Melon", "grape"]
for i in range(len(fruits)):
    if i==2:
        print(fruits[2])




# 28.while dövrüsü ilə listin elementlərini gəz
i=0
fruits=["Apple", "Banana", "Pineapple", "Melon", "grape"]
while len(fruits)>i:
    print(fruits[i])
    i=i+1




# 29.enumerate() ilə hər elementin indeksini və dəyərini birlikdə çap et.
fruits=["Apple", "Banana", "Pineapple", "Melon", "grape"]
for i, x in enumerate(fruits):
    print(i, x)




# 30.Listdəki yalnız cüt indeksdəki elementləri çap et (loop + şərt ilə).
fruits = ["Apple", "Banana", "Pineapple", "Melon", "grape"]
for i in range(len(fruits)):
    if i%2 == 0:
        print(fruits[i])




# 31.List comprehension ilə 1-dən 20-yə kimi olan bütün ədədlər listini yarat.
list = [i for i in range(1, 21)]
print(list)



# 32.Comprehension ilə listdən yalnız 'a' hərfini ehtiva edən sözləri fil­tr et.
fruits=["Apple", "Banana", "Pineapple", "Melon", "grape"]
list = [i for i in fruits  if 'a' in i]
print(list) 



# 33.Comprehension ilə hər ədədin kubunu hesabla.
num=[1,2,3,4,5,6]
cub=[i**3 for i in range(1, 6)]
print(cub) 



# 34.35.Yazanmadim 


# 36.sort() ilə rəqəmlər listini artan sırada sırala.
num=[1,56,5,7,87,34,4,9,91,23,100]
num.sort()
print(num)



# 37.sort(reverse=True) ilə sözlər listini azalan əlifba sırasında sırala.
fruits = ["Apple", "Banana", "Pineapple", "Melon", "grape"]
fruits.sort(reverse=True)
print(fruits)



# 38.sort(key=len) ilə sözlər listini uzunluğuna görə sırala.
fruits = ["Apple", "Banana", "Pineapple", "Melon", "grape"]
fruits.sort(key=len)
print(fruits)




# 39.sorted() ilə orijinal listi dəyişmədən sıralanmış yeni list qaytar.
num=[1,56,5,7,87,34,4,9,91,23,100]
new=sorted(num)
print(num)
print(new)



# 40.reverse() ilə listin elementlərinin sırasını tərsinə çevir.
num=[1,56,5,7,87,34,4,9,91,23,100]
num.reverse()
print(num)




# 41.copy() metodu ilə listin surətini çıxar, orijinalı dəyiş, surətin dəyişmədiyini gör.
fruits = ["Apple", "Banana", "Pineapple", "Melon", "grape"]
new=fruits.copy()
fruits.append("Salam")
print(fruits)
print(new)




# 42.list() konstruktoru ilə listin kopyasını yarat.
fruits = ["Apple", "Banana", "Pineapple", "Melon", "grape"]
new=list(fruits)
fruits.append("Salam")
print(fruits)
print(new)



# 43.Slice [:] ilə tam listin kopyasını çıxar.
fruits = ["Apple", "Banana", "Pineapple", "Melon", "grape"]
new=fruits[:]
fruits.append("Salam")
print(fruits)
print(new)


# 44.Sadə mənimsətmə (=) ilə surət çıxarmağı sına — fərqi sübut et.
fruits = ["Apple", "Banana", "Pineapple", "Melon", "grape"]
new=fruits
fruits.append("Salam")
print(fruits)
print(new)   
Yuxar;dakilara baxsaq gorerik ki salam sozu sadece fruits e add olunub amma burada her ikisne sadece fruitse menimsetmeyime baxmayaraq




# 45.import copy; deepcopy() ilə nested listin tam müstəqil kopyasını yarat.
import copy
list=[[1,2], [3,4]]
new=copy.deepcopy(list)
print(new)




# 46.+ operatoru ilə iki listi birləşdir.
fruit1 = ["Apple", "Banana", "Pineapple"]
fruit2=[ "Melon", "grape"]
print(fruit1+fruit2)


# 47.extend() metodu ilə birinci listə ikinci listin elementlərini əlavə et.
fruit1 = ["Apple", "Banana", "Pineapple"]
fruit2=[ "Melon", "grape"]
fruit2.extend(fruit1)
print(fruit2)




# 48.for loop ilə ikinci listin elementlərini birinciyə append et
fruit1 = ["Apple", "Banana", "Pineapple"]
fruit2=[ "Melon", "grape"]
for x in fruit2:
    fruit1.append(x)
print(fruit1) 



# 49.* operatoru ilə listi üç dəfə təkrar et.
fruit1 = ["Apple", "Banana", "Pineapple"]
print(fruit1*3)




# 50. + ilə birləşdirmə və extend() arasındakı fərqi göstər (in-place vs yeni list).
extend de meselen 1.listi digerine elave edir amma + da iksini 



# 51.append() — listə sondan element əlavə et.
fruits = ["Apple", "Banana", "Pineapple", "Melon", "grape"]
fruits.append("Straberry")
print(fruits)




# 52.clear() — listin bütün elementlərini sil.
fruits = ["Apple", "Banana", "Pineapple", "Melon", "grape"]
fruits.clear()
print(fruits)



# 53.copy() — listin sığ kopyasını qaytar.
fruits = ["Apple", "Banana", "Pineapple", "Melon", "grape"]
new=fruits.copy()
print(new)



# 54.count() — listdə müəyyən dəyərin neçə dəfə göründüyünü tap.
fruits = ["Apple", "Banana", "Apple","Pineapple", "Apple", "Melon", "grape", "Apple",]
new=fruits.count("Apple")
print(new)



