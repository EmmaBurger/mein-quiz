fragen  = {
    "Was ist die Hauptstadt von Deutschland? ": "Berlin",
    "Wie viele Kontinente gibt es auf der Erde? ": "7",
    "Wie Viele Mägen hat eine Kuh? ": "4"}

punkte = 0

for frage, antwort in fragen.items():
    user_antwort = input(frage)
    if user_antwort.strip().lower() == antwort.lower():
        print("Richtig!")
        punkte += 1
    else:
        print(f"Falsch! Die richtige Antwort ist: {antwort}")

print(f"Sie haben {punkte} von {len(fragen)} Fragen richtig beantwortet.")