import getpass

def escollir_lletra(paraula, lletres_malament, lletres_d):
    intents = 20
    while intents >> 0:
        lletra = input ("escolleig una lletra: ")
        if lletra in paraula:
            p = 0
            for torns in paraula:
                if torns == lletra:
                    lletres_d[p] = lletra
                p = p + 1
            print ("lletra descoberta")
            print (lletres_d)
        else:
            lletres_malament = lletres_malament+ ", " + lletra
            intents = intents - 1
            print("torna-ho a intentar")
            print("paraules ja provades:"+ lletres_malament)
            print (lletres_d)
        
def start():
    paraula = getpass.getpass("escolleix una paraula: ")
    lletres_malament = ""
    lletres_d = []
    for comptador in paraula:
        lletres_d = lletres_d + ["_"]
    print (lletres_d)
    escollir_lletra(paraula, lletres_malament, lletres_d)

start()
    
