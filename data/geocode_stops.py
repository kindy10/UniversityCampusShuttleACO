
"""
Geocode all campus stops using OpenStreetMap Nominatim.

Requests are spaced to respect the public Nominatim usage policy.
"""

"""
import time

from data.coordinates import CAMPUS_STOPS
from core.maps_client import geocode_address


for stop in CAMPUS_STOPS:
    search_query = f"{stop['name']}, Isparta, Turkey"

    print(f"\nSearching: {stop['name']}")

    try:
        result = geocode_address(search_query)

        print("Address:", result["formatted_address"])
        print("Latitude:", result["latitude"])
        print("Longitude:", result["longitude"])

    except (ValueError, RuntimeError, Exception) as error:
        print("Could not find this stop:", error)

    # Nominatim's public service requires requests to be limited.
    time.sleep(1.1)
"""


"""
Retry campus locations using alternative OpenStreetMap search names.


import time

from core.maps_client import geocode_address


SEARCHES = {
    "Ertokuş Bey Derslikleri": [
        "Ertokus Bey Derslikleri, Cunur, Isparta, Turkey",
        "Ertokus Bey Amfisi, Isparta, Turkey",
        "Isparta Uygulamali Bilimler Universitesi Ertokus Bey, Isparta",
    ],
    "Gülistan Kız Öğrenci Yurdu": [
        "Gulistan Kiz Ogrenci Yurdu, 271 Cadde, Cunur, Isparta, Turkey",
        "Gulistan Ogrenci Yurdu, Isparta, Turkey",
        "271 Cadde No 4, Cunur, Isparta, Turkey",
    ],
    "ISUBÜ Kamu Misafirhanesi": [
        "ISUBU Misafirhane, Cunur, Isparta, Turkey",
        "Ciftci Egitim Merkezi, Cunur, Isparta, Turkey",
        "Suleyman Demirel Bulvari, Cunur, Isparta, Turkey",
    ],
    "Mihri Hatun Kız Öğrenci Yurdu": [
        "Mihri Hatun Kiz Ogrenci Yurdu, 270 Cadde, Cunur, Isparta, Turkey",
        "Mihri Hatun KYK Yurdu, Isparta, Turkey",
    ],
}


for stop_name, queries in SEARCHES.items():
    print(f"\n{'=' * 55}")
    print("STOP:", stop_name)

    for query in queries:
        try:
            result = geocode_address(query)

            print("Matched query:", query)
            print("Address:", result["formatted_address"])
            print("Latitude:", result["latitude"])
            print("Longitude:", result["longitude"])
            break

        except (ValueError, RuntimeError) as error:
            print("No match:", query)

        except Exception as error:
            print("Request error:", error)

        time.sleep(1.1)

    else:
        print("No matching result found for this stop.")

"""


import time

from core.maps_client import geocode_address


SEARCHES = {
    "Ertokus Bey Derslikleri": [
        "Ertokus Bey Derslikleri, Suleyman Demirel University, Isparta, Turkey",
        "Ertokus Bey Amfisi, Dogu Yerleskesi, Isparta, Turkey",
    ],
    "Gulistan Kiz Ogrenci Yurdu": [
        "271. Cadde No 4, Cunur Mahallesi, Isparta, Turkey",
    ],
    "Mihri Hatun Kiz Ogrenci Yurdu": [
        "270. Cadde No 8/B, Cunur Mahallesi, Isparta, Turkey",
    ],
}

"""

for name, queries in SEARCHES.items():
    print(f"\n--- {name} ---")

    for query in queries:
        try:
            result = geocode_address(query)
            print("Query:", query)
            print("Matched:", result["formatted_address"])
            print("Latitude:", result["latitude"])
            print("Longitude:", result["longitude"])
            break
        except (ValueError, RuntimeError) as error:
            print("Not found:", error)

        time.sleep(1.2)

"""


"""
Geocode the final 10 campus shuttle stops.

Uses OpenStreetMap Nominatim.
Alternative search phrases are provided for locations
that may be indexed under different names.
"""



"""
Geocode the final 10 campus shuttle stops.

Uses OpenStreetMap Nominatim.
Search alternatives help locate buildings indexed under
different names.
"""

import time

from core.maps_client import geocode_address


CAMPUS_SEARCHES = {
    "Orman Fakültesi": [
        "Orman Fakultesi, Isparta, Turkey",
    ],
    "Ziraat Fakültesi": [
        "Ziraat Fakultesi, Isparta, Turkey",
    ],
    "Isparta Meslek Yüksekokulu": [
        "Isparta Meslek Yuksekokulu, Isparta, Turkey",
    ],
    "Prof. Dr. Hasan Gürbüz Bilgi Merkezi": [
        "Prof. Dr. Hasan Gurbuz Bilgi Merkezi, Isparta, Turkey",
    ],
    "Atatürk Kapalı Spor Salonu": [
        "Ataturk Kapali Spor Salonu, Isparta, Turkey",
    ],
    "29 Ekim Olimpik Yüzme Havuzu": [
        "29 Ekim Olimpik Yuzme Havuzu, Isparta, Turkey",
    ],
    
    "Teknoloji Fakültesi": [
        "Teknoloji Fakultesi, Suleyman Demirel University, Isparta, Turkey",
        "Teknoloji Fakultesi, Cunur, Isparta, Turkey",
    ],
    "Erkek KYK Öğrenci Yurdu": [
        "Erkek KYK Yurdu, Cunur, Isparta, Turkey",
        "Erkek Ogrenci Yurdu, Isparta, Turkey",
    ],
    
     "Mihri Hatun Kız Öğrenci Yurdu": [
    "Mihri Hatun Kiz Ogrenci Yurdu, Isparta, Turkey",
    ],

    "ISUBÜ Rektörlük": [
        "ISUBU Rektorlugu, 143 Cadde No:2, Bahcelievler, Isparta, Turkey",
        "143 Cadde No:2, Bahcelievler Mahallesi, Isparta, Turkey",
        "ISUBU 100 Yil Kampusu, Isparta, Turkey",
    ],
}

def main():
    print("=" * 65)
    print("FINAL CAMPUS SHUTTLE STOPS - GEOCODING")
    print("=" * 65)

    successful = 0
    failed = []

    for stop_name, queries in CAMPUS_SEARCHES.items():
        print(f"\nSearching: {stop_name}")
        found = False

        for query in queries:
            try:
                result = geocode_address(query)

                print("Matched query:", query)
                print("Address:", result["formatted_address"])
                print("Latitude:", result["latitude"])
                print("Longitude:", result["longitude"])
                print("OSM ID:", result["place_id"])

                successful += 1
                found = True
                break

            except ValueError:
                print("No match:", query)

            except Exception as error:
                print("Request error:", error)
                break

        if not found:
            failed.append(stop_name)
            print("RESULT: NOT FOUND")

        # Keep requests at least one second apart.
        time.sleep(1.2)

    print("\n" + "=" * 65)
    print(f"Successful locations: {successful}/10")
    print(f"Unresolved locations: {len(failed)}")

    for name in failed:
        print("-", name)


if __name__ == "__main__":
    main()
