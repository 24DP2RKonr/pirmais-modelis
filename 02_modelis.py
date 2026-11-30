import sys

import pandas as pd
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text

# Ieslēdz UTF-8 izvadi, jo Windows citādi var neprast izdrukāt latviešu burtus.
sys.stdout.reconfigure(encoding="utf-8")

df = pd.read_csv("tirs.csv")

# X ir pazīmes, no kurām modelis mācās; y ir atbilde, ko tas mēģina uzminēt.
X = df.drop(columns=["slimiba"])
y = df["slimiba"]

# 20 % rindu atliekam testam; stratify saglabā slimo/veselo attiecību abās daļās, random_state padara sadalījumu atkārtojamu.
X_tren, X_tests, y_tren, y_tests = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Lēmumu koks ar ne vairāk kā 3 jautājumiem pēc kārtas: to var izlasīt un paskaidrot, un tas mazāk iekaļ treniņa datus.
modelis = DecisionTreeClassifier(max_depth=3, random_state=42)
modelis.fit(X_tren, y_tren)

prognoze = modelis.predict(X_tests)
pareizi = (prognoze == y_tests).sum()
precizitate = pareizi / len(y_tests)

# Bāzes līnija: treniņa datos biežāko atbildi nosaucam visām testa rindām.
biezaka = y_tren.mode()[0]
bazes_pareizi = (y_tests == biezaka).sum()
baze = bazes_pareizi / len(y_tests)

print(f"Treniņa rindas: {len(X_tren)}, testa rindas: {len(X_tests)}")
print(f"Modelis: {precizitate:.1%} ({pareizi}/{len(y_tests)}) | Bāzes līnija (vienmēr {biezaka}): {baze:.1%} ({bazes_pareizi}/{len(y_tests)})")
if precizitate > baze:
    print("Modelis pārspēj bāzes līniju.")
else:
    print("Modelis bāzes līniju NEPĀRSPĒJ.")

print("\nKļūdu tabula (rindas = patiesība 0/1, kolonnas = prognoze 0/1):")
print(confusion_matrix(y_tests, prognoze))

# Svarīgums: cik daudz katra kolonna kokā palīdzēja atdalīt slimos no veselajiem (kopā 1).
svarigums = pd.Series(modelis.feature_importances_, index=X.columns).sort_values(ascending=False)
print("\nDivas svarīgākās kolonnas:")
print(svarigums.head(2).round(3).to_string())

print("\nKoka noteikumi:")
print(export_text(modelis, feature_names=list(X.columns)))

# Parāda visas kļūdainās testa rindas; rindas numurs ir tirs.csv faila rinda (1. rinda ir virsraksts).
kludas = X_tests[prognoze != y_tests].copy()
kludas["patiesiba"] = y_tests[prognoze != y_tests]
kludas["prognoze"] = prognoze[prognoze != y_tests]
kludas.index = kludas.index + 2
print("Kļūdainās rindas:")
print(kludas.sort_index().to_string())
