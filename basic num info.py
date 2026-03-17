import requests

API_KEY = "6bfd74eee1c0f3a886e9f7087ad83e15"

def get_number_info(number):
    url = f"http://apilayer.net/api/validate?access_key={API_KEY}&number={number}&format=1"
    
    try:
        response = requests.get(url)
        data = response.json()

        if data["valid"]:
            print("\n✅ Number Information:\n")
            print(f"📞 Number       : {data['international_format']}")
            print(f"🌍 Country      : {data['country_name']}")
            print(f"📍 Location     : {data['location']}")
            print(f"📡 Carrier      : {data['carrier']}")
            print(f"📱 Line Type    : {data['line_type']}")
        else:
            print("\n❌ Invalid phone number!")

    except Exception as e:
        print("⚠ Error:", e)

# ---- User Input ----
number = input("Enter phone number with country code (e.g. +919876543210): ")
get_number_info(number)