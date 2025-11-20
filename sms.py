class kontakt:
    def __init__(self, name, phone, gmail):
        self.name = name
        self.phone = phone
        self.gmail = gmail

class sms:
    def __init__(self, to_name, to_phone, text):
        self.to_name = to_name
        self.to_phone = to_phone
        self.text = text

kontaktlar = []
smslar = []



def view_kontakt():
    if not kontaktlar:
        print("kontakt yo'q")
        return

    for i in kontaktlar:
        print(f"name: {i.name} | phone: {i.phone} | gmail: {i.gmail}")


def add_kontakt():
    name = input("ism: ")
    phone = input("telefon raqam: ")
    gmail = input("gmail: ")

    kontaktlar.append(kontakt(name, phone, gmail))
    print("kontakt qo'shildi")


def update_kontakt():
    name = input("tahrirlanadigan ism: ")

    for i in kontaktlar:
        if i.name == name:
            print("1. ismni o'zgartirish")
            print("2. telefonni o'zgartirish")
            print("3. gmailni o'zgartirish")

            tan = input("tanlang: ")

            if tan == "1":
                i.name = input("yangi ism: ")
            elif tan == "2":
                i.phone = input("yangi telefon: ")
            elif tan == "3":
                i.gmail = input("yangi gmail: ")
            else:
                print("noto'g'ri tanlov")
                return

            print("kontakt yangilandi")
            return

    print("kontakt topilmadi")


def delete_kontakt():
    name = input("o'chiriladigan ism: ")

    for i in kontaktlar:
        if i.name == name:
            kontaktlar.remove(i)
            print("kontakt o'chirildi")
            return

    print("kontakt topilmadi")


def kontakt_menu():
    while True:
        print("\n--- Kontakt menyusi ---")
        print("1. kontaktlarni ko'rish")
        print("2. kontakt qo'shish")
        print("3. kontakt tahrirlash")
        print("4. kontaktni o'chirish")
        print("5. orqaga")

        tanlov = input("tanlang: ")

        if tanlov == "1":
            view_kontakt()
        elif tanlov == "2":
            add_kontakt()
        elif tanlov == "3":
            update_kontakt()
        elif tanlov == "4":
            delete_kontakt()
        elif tanlov == "5":
            break
        else:
            print("noto'g'ri tanlov")


def send_sms():
    if not kontaktlar:
        print("avval kontakt qo'shing")
        return

    name = input("qaysi kontaktga sms yuborasiz? ")

    for i in kontaktlar:
        if i.name == name:
            text = input("xabar matni: ")
            smslar.append(sms(i.name, i.phone, text))
            print("sms yuborildi")
            return

    print("kontakt topilmadi")


def view_sms():
    if not smslar:
        print("sms yo'q")
        return

    for index, s in enumerate(smslar, start=1):
        print(f"{index}. Kimga: {s.to_name} ({s.to_phone}) | Xabar: {s.text}")


def delete_sms():
    if not smslar:
        print("o'chirishga sms yo'q")
        return

    view_sms()
    try:
        index = int(input("qaysi smsni o'chirasiz: "))

        if 1 <= index <= len(smslar):
            smslar.pop(index - 1)
            print("sms o'chirildi")
        else:
            print("noto'g'ri raqam")

    except ValueError:
        print("faqat raqam kiriting")



def sms_menu():
    while True:
        print("\n--- SMS menyusi ---")
        print("1. sms yuborish")
        print("2. smslarni ko'rish")
        print("3. sms o'chirish")
        print("4. orqaga")

        tanlov = input("tanlang: ")

        if tanlov == "1":
            send_sms()
        elif tanlov == "2":
            view_sms()
        elif tanlov == "3":
            delete_sms()
        elif tanlov == "4":
            break
        else:
            print("noto'g'ri tanlov")



def main_menu():
    while True:
        print("\n=== Asosiy menyu ===")
        print("1. kontakt bo'limi")
        print("2. xabarlar bo'limi")
        print("3. chiqish")

        tanlov = input("tanlang: ")

        if tanlov == "1":
            kontakt_menu()
        elif tanlov == "2":
            sms_menu()
        elif tanlov == "3":
            print("tugadi")
            break
        else:
            print("xato")

main_menu()
