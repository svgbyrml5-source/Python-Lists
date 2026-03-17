# 1.Üç fərqli data tipindən (string, int, bool) ibarət list yarat və çap et.
list=["Sevgi", 20, True]
print(list)


# 2.Bir listin type()-ini yoxla — nəticəsi nə olur?
list=["Sevgi", 20, True]
print(type(list))


# 3.len() funksiyası ilə listin uzunluğunu tap.
list=["Sevgi", 20, True]
print(len(list))


# 4.List dəyişməzdir (immutable) yoxsa dəyişkən (mutable)? Bunu kodla sübut et. 
list=["Sevgi", 20, True]
list[1]="Salam"
print(list) 


# 5.İçindəki elementlər eyni olan iki list yarat, == ilə müqayisə et.
list1=["Sevgi", 20, True]
list2=["Sevgi", 20, True]
if list1==list2:
    print("Beraberdir")
else:
    print("beraber deyil")



# 6.Listdəki ikinci elementə indeks ilə müraciət et.
list=["Sevgi", 20, True]
print(list[1])


# 7.Mənfi indeks istifadə edərək sondan ikinci elementi götür.
list=["Sevgi", 20, True]
print(list[-2])


# 8.Slice ilə listdəki 2-ci-dən 4-cü elementə qədər olan hissəni götür.
list=["Sevgi", "Fidan", "Gulnur","Nuray", "Muradd","Cavo", "Murii"]
new=list[1:4]
print(new)



# 9.Slice-da başlanğıc və son indeksi boş buraxaraq listin əvvəlindən/sonundan götür.
list=["Sevgi", "Fidan", "Gulnur","Nuray", "Muradd","Cavo", "Murii"]
new=list[:]
print(new)



# 10.in operatoru ilə bir elementin listdə olub-olmadığını yoxla.
names=["Sevgi", "Fidan", "Gulnur","Nuray", "Muradd","Cavo", "Murii"]
if "Sevgi" in names:
    print("Okey")
else:
    print("no")



# 11.Listin birinci elementini başqa bir dəyərlə əvəz et.
names=["Sevgi", "Fidan", "Gulnur","Nuray", "Muradd","Cavo", "Murii"]
names[0]="Yusif"
print(names)


# 12.Slice assignment ilə listin 2-5-ci elementlərini eyni anda dəyiş.
names=["Sevgi", "Fidan", "Gulnur","Nuray", "Muradd","Cavo", "Murii"]
names[2:6]= ["Salam", "Salam", "Salam", "Salam"]
print(names)



# 13.Slice assignment ilə 2 elementi 3 yeni dəyərlə əvəz et (uzunluq dəyişsin).
names=["Sevgi", "Fidan", "Gulnur","Nuray", "Muradd","Cavo", "Murii"]
a= names[2:5]= ["Salam", "Salam", "Salam"]
print(len(names))
print(len(a))



# 14.Slice assignment ilə listin əvvəlinə yeni elementlər əlavə et (heç nə silmə).
names=["Sevgi", "Fidan", "Gulnur","Nuray", "Muradd","Cavo", "Murii"]
names[0:0] = ["Ilknur", "Yusif"]
print(names)


# 15.Listin son iki elementini slice assignment ilə sil.
names=["Sevgi", "Fidan", "Gulnur","Nuray", "Muradd","Cavo", "Murii"]
del names[-2:]
print(names)


# 16.append() ilə listə yeni bir element əlavə et.
names=["Sevgi", "Fidan", "Gulnur","Nuray", "Muradd","Cavo", "Murii"]
names.append("Helin")
print(names)


# 17.insert() ilə listin ortasına (indeks 2-yə) bir element daxil et.
names=["Sevgi", "Fidan", "Gulnur","Nuray", "Muradd","Cavo", "Murii"]
names.insert(2, "Helin")
print(names)



# 18.extend() ilə bir listi digər listin sonuna birləşdir.
name1=["Sevgi", "Fidan", "Gulnur","Nuray"]
name2= ["Muradd","Cavo", "Murii"]
name1.extend(name2)
print(name1)



# 19.extend() ilə bir tuple-ın elementlərini listə əlavə et
name1=["Sevgi", "Fidan", "Gulnur","Nuray"]
name2= ("Muradd","Cavo", "Murii")
name1.extend(name2)
print(name1)



# 20.+ operatoru ilə iki listi birləşdir (yeni list yarat).
name1=["Sevgi", "Fidan", "Gulnur","Nuray"]
name2= ["Muradd","Cavo", "Murii"]
names=name1+name2 
print(names)



# 21.remove() ilə listdən müəyyən bir dəyəri sil.
names=["Sevgi", "Fidan", "Gulnur","Nuray"]
names.remove("Sevgi")
print(names)



# 22.pop() ilə sonuncu elementi listdən çıxar.
names=["Sevgi", "Fidan", "Gulnur","Nuray", "Muradd","Cavo", "Murii"]
names.pop()
print(names)



# 23.pop(1) ilə ikinci elementi listdən çıxar.
names=["Sevgi", "Fidan", "Gulnur","Nuray", "Muradd","Cavo", "Murii"]
names.pop(1)
print(names)



# 24.del açar sözü ilə listin ilk elementini sil.
names=["Sevgi", "Fidan", "Gulnur","Nuray", "Muradd","Cavo", "Murii"]
del names[0]
print(names)



# 25.clear() ilə listin bütün elementlərini sil (list özü qalsın).
names=["Sevgi", "Fidan", "Gulnur","Nuray", "Muradd","Cavo", "Murii"]
names.clear()
print(names)