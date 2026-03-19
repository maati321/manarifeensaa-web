import datetime
import time

# Daataa kuusaa yeroo gabaabaa
appointments = []
haircut_prices = {"Gatii": "Hanga ammaa hin murteeffamne"}
stylists = ["Fiqiruu", "Tamoo", "Biqilaa"]
ADMIN_PASSWORD = "f321"

def clear_old_appointments():
    """Tartiiba sa'aatii 24 olii ofumaan balleessa"""
    now = datetime.datetime.now()
    global appointments
    appointments = [a for a in appointments if now - a['created_at'] < datetime.timedelta(hours=24)]

def main_menu():
    clear_old_appointments()
    print("\n" + "="*40)
    print("  Baga Nagaan Dhuftan Mana Rifeensaa\n        Sirreeffannaa Fedhoo")
    print("="*40)
    print("1. Tartiiba Qabadhu (Maammila)")
    print("2. Galmee Admin (Hojjetaa)")
    print("3. Gatii Rifeensaa Ilaali")
    print("4. Ba'i")
    
    choice = input("\nFilannoo kee galchi (1-4): ")
    return choice

def customer_booking():
    print("\n--- Tartiiba Qabachuu ---")
    name = input("Maqaa kee: ")
    
    print("\nNamoota Rifeensa Sirreessan:")
    for i, s in enumerate(stylists, 1):
        print(f"{i}. {s}")
    
    s_choice = int(input("Eenyu bira dhaquu barbaadda? (Lakkoofsa): ")) - 1
    selected_stylist = stylists[s_choice]
    
    print("\nYeroo itti dhuftu (Fkn. 10:30): ")
    book_time = input("Sa'aatii: ")

    # Checking 10-minute interval (Logic salphaa)
    # Beellama dhumaa wajjin wal bira qabuuf
    if appointments:
        last_time = appointments[-1]['time']
        print(f"(Hubachiisa: Beellamni dhumaa {last_time} irratti qabameera. Gidduun daqiiqaa 10 eegamaa dha.)")

    new_app = {
        "name": name,
        "stylist": selected_stylist,
        "time": book_time,
        "created_at": datetime.datetime.now()
    }
    
    appointments.append(new_app)
    print(f"\nGalatoomaa {name}! Tartiibni kee {selected_stylist} biratti sa'a {book_time} irratti qabameera.")

def admin_panel():
    pw = input("Password Admin galchi: ")
    if pw != ADMIN_PASSWORD:
        print("Password dogoggora!")
        return

    while True:
        print("\n--- Admin Panel ---")
        print("1. Tartiiba Maammiltootaa Ilaali")
        print("2. Gatii Rifeensaa Barreessi")
        print("3. Tartiiba Hunda Haqi")
        print("4. Menuu Guddaatti Deebi'i")
        
        adm_choice = input("Filannoo kee: ")
        
        if adm_choice == "1":
            print("\n--- Galmee Tartiibaa ---")
            if not appointments:
                print("Tartiibni qabame hin jiru.")
            for i, a in enumerate(appointments, 1):
                print(f"{i}. {a['name']} - {a['stylist']} - Sa'a: {a['time']}")
        
        elif adm_choice == "2":
            price = input("Gatii haaraa galchi: ")
            haircut_prices["Gatii"] = price
            print("Gatiin rifeensaa sirreeffameera!")
            
        elif adm_choice == "3":
            confirm = input("Tartiiba hunda haquu barbaadda? (e/m): ")
            if confirm.lower() == 'e':
                appointments.clear()
                print("Tartiibni hundi haqameera.")
        
        elif adm_choice == "4":
            break

# Hojii jalqabaa
while True:
    user_choice = main_menu()
    
    if user_choice == "1":
        customer_booking()
    elif user_choice == "2":
        admin_panel()
    elif user_choice == "3":
        print(f"\nGatii Rifeensaa Yeroo Ammaa: {haircut_prices['Gatii']}")
    elif user_choice == "4":
        print("Galatoomaa, nagaatti!")
        break
    else:
        print("Filannoo sirrii miti!")