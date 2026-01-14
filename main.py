# # 2
# a = int(input("Rang kiriting: "))
#
# if a == "qizil":
#     print("Toxtang")
# elif a == "sariq":
#     print("Tayyorlaning")
# elif a == "yashil" and "yol bosh bola":
#     print("Yuring")
# elif a == "yashil" and "band":
#     print("Kuting")
#
# # 3
# a = int(input("Soat kiriting: "))
#
# if a <= 6 and 11:
#     print("Ertalabgi dori")
# elif a <= 12 and 17:
#     print("Kunduzgi dori")
# elif a <= 18 and 23:
#     print("Kechgi dori")
# elif a <= 0 and 5:
#     print("Hozir dori ichish kerak emas!")
#
# # 4
# a = int(input("Harorat kiriting: "))
#
# if a <= 0:
#     print("Qalin palto, qolqop kiying")
# elif a > 0 or a < 15:
#     print("Jaket kiying!")
# elif a > 15 or a < 25:
#     print("Fudbolka yetarli")
# elif a > 25:
#     print("Yengil kiyim, soyabon oling")
#
# # 5
# sinf = int(input("O‘quvchi sinfini kiriting (1-9): "))
# sumka = float(input("Sumka og‘irligini kiriting (kg): "))
#
# if 1 <= sinf <= 4 and sumka > 2:
#     print("Og‘ir, kamaytiring!")
# elif 5 <= sinf <= 9 and sumka > 4:
#     print("Og‘ir, kamaytiring!")
# else:
#     print("Sumka og‘irligi me’yorida.")
#
# # 6
# a = int(input("Yosh kiriting: "))
# b = int(input("Holatni kiriting: "))
# if a < 10 or a > 70:
#     print("Zudlik bilan")
#     if b == "og'ir":
#         print("1 soat ichida!")
#     else:
#         print("3-soat ichida!")
#
# # 7
# kun = input("Kun (dam olish / ish): ")
# km = float(input("Masofa (km): "))
#
# if kun == "dam olish":
#     summa = km * 3600
# else:
#     summa = km * 3000
#
# if km >= 10:
#     summa = summa * 0.9
#
# print("Narx:", summa, "so'm")
#
# # 8
# y = int(input("Yomgir %: "))
# t = int(input("Harorat °C: "))
#
# if y >= 70:
#     print("Uyda qoling")
# elif t < 5:
#     print("Juda sovuq")
# else:
#     print("Sayrga boring")
