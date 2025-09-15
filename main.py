print("Homero llega tarde al trabajo")

fue_visto = input("¿Burns lo vio? (si/no): ")

if fue_visto == "si":
    print("Burns lo reta.")
    print("Homero pone una excusa ridícula.")
    le_cree = input("¿Burns le cree? (si/no): ")
    if le_cree == "si":
        print("Homero sigue llegando tarde.")
    else:
        print("Marge envía una carta que calma a Burns.")
        print("Homero sigue llegando tarde.")
else:
    print("Homero sigue llegando tarde.")