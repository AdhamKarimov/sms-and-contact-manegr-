class Sms:
    def __init__(self,kimga,telefonraqam,xabar):
        self.kimga=kimga
        self.telefonraqam = telefonraqam
        self.xabar=xabar
sms1=Sms('Ali','+998930008899','salom')
sms_baza=[sms1]
def view_sms(s:list):
    i=1
    for item in s:
        print(f"{i}.kimga:{item.kimga} telefon raqami:{item.telefonraqam}  xabar:{item.xabar}")
        i+=1
def sms_yuborish(s:list):
    telefonraqam=input("telefonraqam kiriting")
    xabar=input("xabarni kiriting")
    kimga="raqam topilmadi"
    for k in baza:
        if k.telefonraqami==telefonraqam:
            kimga=k.ismi
    smsw=Sms(kimga,telefonraqam,xabar)
    s.append(smsw)


def sms_ochirish(s:list):
    if not s:
        print("xabarlar yo'q")
        return
    view_sms(s)
    while True:
        try:
            i = int(input("o'chirish uchuchun ro'yxatdagi raqamlarni kiriting"))
            if 1 <= i <= len(s):
                del s[i - 1]
                print("muvaffaqiyatli o'chirildi")
                break
            else:
                print("royxatdagi raqamni kiriting")
        except:
            print("Faqat raqam kiriting")
def sms_manegr(s:list):
    while True:
        kod=input("1.sms yuborish \n2.sms ko'rish\n3.sms o'chirish\n4.chiqish")
        if kod=="1":
            sms_yuborish(s)
        elif kod=="2":
            view_sms(s)
        elif kod=="3":
            sms_ochirish(s)
        elif kod =="4":
            break
import re
ismtekshirish=r"^[A-Za-zʼ'‘’\-]+(?: [A-Za-zʼ'‘’\-]+)*$"
telefonraqamtek=r"^[\+]?[(]?[0-9]{3}[)]?[-\s\.]?[0-9]{3}[-\s\.]?[0-9]{4,6}$"
emailtekshirish=r"[^@ \t\r\n]+@[^@ \t\r\n]+\.[^@ \t\r\n]+"


class kontakt:
    def __init__(self,ismi,telefonraqami,email):
        self.ismi=ismi
        self.telefonraqami=telefonraqami
        self.email=email
kontakt1=kontakt('Ali','+998930008899','ali@gmail.com')
baza=[kontakt1]

def view_kontakt(s:list):
    i=1
    for item in s:
        print(f"{i}.ismi: {item.ismi} telefon raqami: {item.telefonraqami} email: {item.email}")
        i+=1

def add_kontakt(s:list):
    kontaktw = kontakt(ismtek(), telefontek(), emailtek())
    s.append(kontaktw)
def ismtek():
    while True:
        ismi=input("ismi kiriting")
        if re.match(ismtekshirish,ismi):
            return ismi
        else:
            print("ism xato qayta kiriting")
def telefontek():
    while True:
        telefonraqami=input("telefon raqami kiriting")
        if re.match(telefonraqamtek,telefonraqami):
            return telefonraqami
        else:
            print("telefon raqam xato qayta kiriting")
def emailtek():
    while True:
        email=input("email kiriting")
        if re.match(emailtekshirish,email):
            return email
        else:
            print("emai xato qayta kiriting")
def ochirish(s:list):
    if not s:
        print("kontakt yo'q")
        return
    view_kontakt(s)
    while True:
        try:
            i=int(input("o'chirish uchun kontakt raqam kiriting"))
            if 1<=i<=len(s):
                del s[i-1]
                print("muvaffaqiyatli o'chirildi")
                break
            else:
                print("royxatdagi raqamni kiriting")
        except:
            print("Faqat raqam kiriting")
def tahrirlash(s:list):
    if not s:
        print("kontakt yo'q")
        return
    view_kontakt(s)
    while True:
        try:
            i=int(input("tahrirlash uchun kontakt raqamini kiriting"))
            if 1<=i<=len(s):
                kontakts=s[i-1]
                while  True:
                    print("nimani tahrirlamoqchisiz")
                    print("1.ism")
                    print("2.telefon raqam")
                    print("3.email")
                    print("4.chiqish")
                    tanlov=input("tanlovni kiriting")
                    if tanlov=="1":
                        yangi_ism=input(f"yangi ism kiriting{kontakts.ismi}")
                        if yangi_ism.strip():
                            if re.match(ismtekshirish,yangi_ism):
                                kontakts.ismi=yangi_ism
                            else:
                                print("ism xato eski ism saqlandi")
                    elif tanlov=="2":
                        yangi_tel=input(f"yangi telefon raqam kiriting{kontakts.telefonraqami}")
                        if yangi_tel.strip():
                            if re.match(telefonraqamtek,yangi_tel):
                                kontakts.telefonraqami=yangi_tel
                            else :
                                print("telefon raqam xato eski telefon raqam saqlandi")
                    elif tanlov=="3":
                        yangi_email=input(f"yangi email kiriting{kontakts.email}")
                        if yangi_email.strip():
                            if re.match(emailtekshirish,yangi_email):
                                kontakts.email=yangi_email
                            else:
                                print("email xato eski email saqlandi")
                        print("kontakt muvofaqiyatli tahrirlandi")
                        break
                    elif tanlov=="4":
                        break
                    else:
                        print("ro'yxatdagi raqamni kiriting")
                break
        except:
            print("ro'yxatdagi raqamlardan birini kiriting")
def kontakt_manegr(s:list):
    while True:
        kod=input("1.Kontaktlarni ko'rish \n2.Kontakt qo'shish \n3.Kontakt o'chirish \n4.Kontakt tahrirlash \n5.chiqish -->>")
        if kod=="1":
            view_kontakt(s)
        elif kod=="2":
            add_kontakt(s)
        elif kod=="3":
            ochirish(s)
        elif kod=="4":
            tahrirlash(s)
        elif kod=="5":
            break
        else:
            print("1,2yoki3 tanlovlarning birini tanlang")

def manegr():
    while True:
        kod=input("1.kontakt manegr\n2.sms manager")
        if kod=="1":
            kontakt_manegr(baza)
        elif kod=="2":
            sms_manegr(sms_baza)
manegr()
