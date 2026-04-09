# def toliq_ism_yasa(ism,familiya):
#     """To'liq ism qaytarufchi funcsiya"""
#     toliq_ism=f"{ism} {familiya}"
#     return toliq_ism.title() # qiymat qaytarish uchun return operatorini ishlatamiz

# print(toliq_ism_yasa.__doc__)
# talaba1=toliq_ism_yasa("maftuna","kamilova") 
# talaba2=toliq_ism_yasa("shodiya","rustambekova")
# talaba3 = toliq_ism_yasa("makhliyo", "otranazarova")
# talaba4=toliq_ism_yasa("ziyoda","berdiyeva")
# talaba5=toliq_ism_yasa("umida","batirbayevna")
# print(talaba1)
# print(talaba2)
# print(talaba3)
# print(talaba4)
# print(talaba5)

# def toliq_ism_yasa(ism,familiya,otasining_ismi=" "):
#     """To'liq ism qaytaruvchi funcsiya"""
#     if otasining_ismi:
#         toliq_ism=f"{ism} {familiya} {otasining_ismi}"
#     else:
#         toliq_ism=f"{ism} {familiya}"
#     return toliq_ism.title()

# talaba1=toliq_ism_yasa("maftuna","kamilova") 
# talaba2=toliq_ism_yasa("shodiya","rustambekova","Ulugbek qizi")
# print(talaba1)
# print(talaba2)


# def avto_info(kompaniya,model,rang,karobka,yil,narx=None):
#     avto={
#         "kompaniya":kompaniya,
#         "model":model,
#         "rang":rang,
#         "karobka":karobka,
#         "yil":yil,
#         "narx":narx
#     }
#     return avto

# avto1=avto_info("GM","Malibu","qora","avtomat",2020)
# avto2=avto_info("Toyota","Camry","oq","mexanika",2021,35000)
# avtolar=[avto1,avto2]
# print("Onlayn bozordagi mavjud avtomobillar: ")

# for avto in avtolar:
#     if avto["narx"]:
#         narx=avto["narx"]
#     else:
#         narx ="Noma'lum"
#     print(f"{avto['rang']} {avto['model']}. Narhi: {narx}")



# def oraliq(min,max,qadam=1):
#     sonlar=[]
#     while min<max:
#         sonlar.append(min)
#         min+=qadam
#     return sonlar


# print(oraliq(1,10+1))
# print(oraliq(0,10+1,2))



# print("Saytimizdagi avtolar ro'yxatini shakllantiramiz.")
# avtolar=[]
# while True:
#     print("\n Quyidagi mal'umotlarni kiriting: ")
#     kompaniya=input("Ishlab chiqaruvchi: ")
#     model=input("Modeli: ")
#     rangi=input("Rangi: ")
#     korobka=input("Korobka: ")
#     yili=input("Ishlab chiqarilgan yili: ")
#     narhi=input("Narhi: ")
    

#     avtolar.append(avto_info(kompaniya,model,rangi,korobka,yili,narhi))

#     javob=input("Yana avto qo'shasizmi? (yes/no): ")
#     if javob == "no":
#         break


#Amaliyot
# # 1-masala
# def foidalanuvchi(ism,familiya,tugilgan_yil,email=None,tel=None):
#     """Foidalanuvchi haqida ma'lumot qaytaruvchi funksiya"""
#     foidalanuvchi={
#         "ism":ism,
#         "familiya":familiya,
#         "tugilgan_yil":tugilgan_yil,
#         "email":email,
#         "tel":tel
#     }
#     return foidalanuvchi
    

# foidalanuvchi1=foidalanuvchi("maftuna","kamilova",2000,"maftuna@gmail.com","901234567")
# print(foidalanuvchi1)


# 2-masala
# while True:
#     foidalanuvchilar=[]
#     print("\nFoydalanuvchi haqida ma'lumot kiriting: ")
#     ism=input("Ismi: ")
#     familiya=input("Familiyasi: ")
#     tugilgan_yil=input("Tugilgan yili: ")
#     email=input("Email manzili: ")
#     tel=input("Telefon raqami: ")
#     foidalanuvchi_info=foidalanuvchi(ism,familiya,tugilgan_yil,email,tel)
#     foidalanuvchilar.append(foidalanuvchi_info)
#     javob=input("Yana ma'lumot qo'shasizmi? (yes/no): ")
#     if javob=="no":
#         break
# print("Foydalanuvchilar ro'yxati: ")
# for i in range(len(foidalanuvchilar)):
#     print(f"{i+1}. {foidalanuvchilar[i]['ism']} {foidalanuvchilar[i]['familiya']}",end="")
#     print(f" ({foidalanuvchilar[i]['tugilgan_yil']})",end="")
#     if foidalanuvchilar[i]['email']:
#         print(f" - {foidalanuvchilar[i]['email']}",end="")
#     if foidalanuvchilar[i]['tel']:
#         print(f" - {foidalanuvchilar[i]['tel']}",end="")

# # 3-masala
# def son(a,b,c):
#     sonlar=[a,b,c]
#     print(max(sonlar))

# son(5,10,3)



# 4-masala
# def aylana_info_yasa(radius):
#     radius = float(radius)

#     aylana_info = {
#         "radius": radius,
#         "diametr": 2 * radius,
#         "perimetr": 2 * 3.14 * radius,
#         "yuzi": 3.14 * radius ** 2
#     }

#     return aylana_info


# # foydalanuvchidan olish
# r = input("Doiraning radiusini kiriting: ")
# aylana = aylana_info_yasa(r)

# print(aylana)

