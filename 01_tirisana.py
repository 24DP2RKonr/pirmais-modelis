import sys

import pandas as pd

# Ieslēdz UTF-8 izvadi, jo Windows citādi var neprast izdrukāt latviešu burtus.
sys.stdout.reconfigure(encoding="utf-8")

# Nolasa neapstrādāto failu; to tikai lasām un nekad nepārrakstām, lai oriģināls paliktu tāds, kā lejupielādēts.
df = pd.read_csv("dati/data.csv")
sakuma = len(df)
print("Trūkstošās vērtības pa kolonnām (tikai kolonnas, kurās tādas ir):")
print(df.isna().sum()[df.isna().sum() > 0].to_string())

# Izmet pilnīgi vienādas rindas, jo viens un tas pats pacients nedrīkst nonākt gan treniņa, gan testa daļā (šajos datos tādu izrādījās 0).
pirms = len(df)
df = df.drop_duplicates()
izmesti_dublikati = pirms - len(df)

# Izmet rindas bez "ca" (iekrāsoto asinsvadu skaits), jo šo medicīnisko mērījumu nevar droši uzminēt un tādu rindu ir maz.
pirms = len(df)
df = df.dropna(subset=["ca"])
izmesti_ca = pirms - len(df)

# Izmet rindas bez "thal" (sirds izotopu testa rezultāts), jo tas ir kategorijas kods, kuram vidējā vērtība neko nenozīmē.
pirms = len(df)
df = df.dropna(subset=["thal"])
izmesti_thal = pirms - len(df)

# Pārvērš "ca" un "thal" par veseliem skaitļiem, jo tukšo vērtību dēļ pandas tos nolasīja kā 0.0, 3.0 utt., lai gan tie ir skaits un kods.
df = df.astype({"ca": int, "thal": int})

# Izveido mērķi "slimiba" (0 = nav, 1 = ir), jo oriģinālajā "num" slimība sadalīta pakāpēs 1-4 un dažās pakāpēs ir ļoti maz pacientu.
df["slimiba"] = (df["num"] > 0).astype(int)

# Izmet kolonnu "num", jo no tās mērķis ir izveidots un modelis citādi vienkārši nolasītu pareizo atbildi.
df = df.drop(columns=["num"])

# Saglabā sakārtotos datus jaunā failā bez rindu numuru kolonnas, jo tā modelim nav pazīme.
df.to_csv("tirs.csv", index=False)

print(f"\nRindu sākumā: {sakuma}")
print(f"Izmests - dublikāti: {izmesti_dublikati}")
print(f"Izmests - trūkst ca: {izmesti_ca}")
print(f"Izmests - trūkst thal: {izmesti_thal}")
print(f"Rindu beigās: {len(df)}")
