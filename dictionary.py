#Task1


##dict = { 
##'Asia': { 'population': 4545133094, 'area': 31033131 }, 
##'Africa': { 'population': 1287920518, 'area': 29648481 }, 
##'Europe': { 'population': 742648010, 'area': 22134900 }, 
##'North America': { 'population': 587615976, 'area': 21329926 }, 
##'South America': { 'population': 428240515, 'area': 17461112 }, 
##'Australia/Oceania': { 'population': 41261212, 'area': 8486460 }, 
##'Antarctica':	 { 'population': 0, 'area': 13720000 } 
##} 
##
##new_dict = {
##}
##for i in dict:
##    if dict[i]['population'] > 1000000000:
##        new_dict[i] = dict[i]
##print(new_dict)


#Task2


##users = { 
##"maximus" :"password1", 
##"asterix" : "password2", 
##"starrex" : "password3" 
##} 
##
##istifadeci_adi = input("Istifadeci adi daxil edin: ")
##sifre = input("Sifreni daxil edin: ")
##if istifadeci_adi in users.keys():
##    if sifre in users.values():
##        print(f'{istifadeci_adi} salam, sisteme xos gelmissiniz!')
##    else:
##        print("Sifre yanlisdir!")    
##else:
##        print("Istifadeci movcud deyil!")
    

#Task3

##a = input("Setir daxil edin: ")
##dict = {}
##for i in a:
##    if i in dict.keys():
##        dict[i] += 1
##    else:
##        dict[i] = 1
##print(dict)
    

#Task4


##dict = { 
##'n1': 'gmc', 
##'n2': 'bmw', 
##'n3': 'kia', 
##'n4': 'bmw', 
##'n5': 'audi'
##} 
##list = []
##new = {}
##for k,i in dict.items():
##    if not i in list:
##        list += [i]
##        new[k] = i
##print(new)


#Task5
#a)

##Data={ 
##'Robert': {'IELTS': 9.0, 'IKT':98, 'Giris_bali': 690}, 
##'Juliet': {'IELTS': 7.0, 'IKT':100, 'Giris_bali': 650},
##'Tom': {'IELTS': 6.5, 'IKT':89, 'Giris_bali': 640} 
##} 
##k = ""
##t = ""
##list = []
##ielts = 0
##ikt = 0
##for i in Data:
##    if Data[i]["IELTS"] > ielts:
##        ielts = Data[i]["IELTS"]
##        k = i
##    if Data[i]["IKT"] > ikt:
##        ikt = Data[i]["IKT"]
##        t = i
##list = list + [k] + [t]
##print(list)
        











#Task1


##dict = { 
##'Asia': { 'population': 4545133094, 'area': 31033131 }, 
##'Africa': { 'population': 1287920518, 'area': 29648481 }, 
##'Europe': { 'population': 742648010, 'area': 22134900 }, 
##'North America': { 'population': 587615976, 'area': 21329926 }, 
##'South America': { 'population': 428240515, 'area': 17461112 }, 
##'Australia/Oceania': { 'population': 41261212, 'area': 8486460 }, 
##'Antarctica':	 { 'population': 0, 'area': 13720000 } 
##} 
##
##new = {}
##for i in dict:
##    if dict[i]["population"] > 1000000000:
##        new[i] = dict[i]
##print(new)
    


#Task2


##users = { 
##"maximus" :"password1", 
##"asterix" : "password2", 
##"starrex" : "password3" 
##} 
##
##istifadeci_adi = input("Istifadeci adi daxil edin: ")
##sifre = input("Sifre daxil edin: ")
##if istifadeci_adi in users:
##    if sifre in users[istifadeci_adi]:
##        print("Xos geldin")
##    else:
##        print("Sifre sehvdir")
##else:
##    print("Istifadeci adi sehvdir")



##Task3


##a = input()
##dict = {}
##for i in a:
##    if not i in dict:
##        dict[i] = 1
##    else:
##        dict[i] += 1
##print(dict)


##Task4


##dict = { 
##'n1': 'gmc', 
##'n2': 'bmw', 
##'n3': 'kia', 
##'n4': 'bmw', 
##'n5': 'audi'
##} 
##
##new_dict = {}
##list = []
##for k,t in dict.items():
##    if not t in list:
##        list += [t]
##        new_dict[k] = t
##print(new_dict)
        
        

#Task5

##Data={ 
##'Robert': {'IELTS': 9.0, 'IKT':98, 'Giris_bali': 690}, 
##'Juliet': {'IELTS': 7.0, 'IKT':100, 'Giris_bali': 650},
##'Tom': {'IELTS': 6.5, 'IKT':89, 'Giris_bali': 640} 
##}
##
##list = []
##max_ielts = 0
##k = ""
##t = ""
##max_ict = 0
##for i in Data:
##    if Data[i]["IELTS"] > max_ielts:
##        max_ielts = Data[i]["IELTS"]
##        k = i
##    if Data[i]["IKT"] > max_ict:
##        max_ict = Data[i]["IKT"]
##        t = i
##list = list + [k] + [t]
##print(list)
        


#Task6

##eded = float(input())
##tam = int(eded)
##
##kesr = ""
##if int(eded) != eded:
##    eded = eded - int(eded)
##    a = str(eded)
##    k = ""
##    for i in range(len(a)):
##        if a[i] ==".":
##            k = a[i+1:]
##            break
##    kesr = " and " + str(k) + "/" + str(10 ** len(k))
##dict = { "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4,
##         "five": 5, "six": 6, "seven": 7, "eight": 8,
##         "nine": 9, "ten": 10, "eleven": 11, "twelve": 12,
##         "thirteen": 13, "fourteen": 14, "fifteen": 15,
##         "sixteen": 16, "seventeen": 17, "eighteen": 18,
##         "nineteen": 19, "twenty": 20, "thirty": 30, "forty": 40,
##         "fifty": 50, "sixty": 60, "seventy": 70, "eighty": 80,
##         "ninety": 90, "hundred": 100
##       }
##new = ""
##if tam <= 20:
##    for i in dict:
##        if dict[i] == tam:
##            new = i
##else:
##    count = 0
##    while tam > 0:
##        reqem = tam % 10
##        for i in dict:
##            if dict[i] == 10 ** count * reqem:
##                count += 1
##                new = i + " " + new
##                break
##        tam //= 10
##new += kesr
##print(new)

    
            







































