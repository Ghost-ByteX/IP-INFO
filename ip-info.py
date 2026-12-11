from banner import show_banner
show_banner("IP INFO", "v2.0", "EMON")

import requests

ip = input("Enter target ip :")
req = requests.get("http://ip-api.com/json/" + ip)
data = req.json()
print(f"IP          : {data['query']}")
print(f"Status      : {data['status']}")
print(f"Country     : {data['country']}")
print(f"Country Code: {data['countryCode']}")
print(f"Region      : {data['regionName']}")
print(f"Region Code : {data['region']}")
print(f"City        : {data['city']}")
print(f"ZIP Code    : {data['zip']}")
print(f"Latitude    : {data['lat']}")
print(f"Longitude   : {data['lon']}")
print(f"Timezone    : {data['timezone']}")
print(f"ISP         : {data['isp']}")
print(f"Org         : {data['org']}")
print(f"AS Name     : {data['as']}")
print(f"Google Map  : https://www.google.com/maps?q={data['lat']},{data['lon']}")
