import os
import random
import time
import speech_recognition as sr
gp = 0
gf = 0
gm = 0
gpfc = 0
facil = ["agenda", "ami", "souris", "oui", "bonjour", "bonsoir", "clavier"]
intermedio = ["ordinateur", "algorithme", "développeur", "bonne journée", "exécutable", "commande", "écouteurs"]
dificil = ["réseau neuronal", "apprentissage automatique", "intelligence artificielle", "conférencier", "système opérateur", "appareil photo", "navigateur Internet"]
print("Bienvenido a las Francesadas")
time.sleep(1)
print("Como se juega: cuando aparece el mensaje'La palabra es...' tienes que decir la palabra con buena pronunciación de francés")
time.sleep(1)
print("Disfruta!!!")
print("-----------------------------------------------------")
time.sleep(2)
print("Cargando...")
time.sleep(1)
ele = int(input("Elige dificultad(0=prueba:para los negados del frances, 1=fácil:se elegirán una palabra fácil, una medio y una díficil, 2=medio: se elegirán dos medio y una díficil, 3=pesadilla de Fredy Cruger:se elegirán tres dificiles):"))
time.sleep(1)
if ele == 0:
    n1p = random.choice(facil)
    n2p = random.choice(facil)
    n3p = random.choice(facil)
    print("3")
    time.sleep(1)
    print("2")
    time.sleep(1)
    print("1")
    time.sleep(1)
    print("YA!")

    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("La palabra es", n1p)
        audio = r.listen(source)
    try:
        print("El reconocimiento de voz de Google cree que dijiste " + r.recognize_google(audio, language="fr-FR"))
        if r.recognize_google(audio, language="fr-FR") == n1p:
            print("Bien!")
            gp += 1
            print("Llevas", gp, "palabras bien hechas")
            time.sleep(3)
    except sr.UnknownValueError:
        print("El reconocimiento de voz de Google no pudo entender el audio")
    except sr.RequestError as e:
        print("No se pudieron solicitar resultados del servicio de reconocimiento de voz de Google; {0}".format(e))
    
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("La palabra es", n2p)
        audio = r.listen(source)
    try:
        print("El reconocimiento de voz de Google cree que dijiste " + r.recognize_google(audio, language="fr-FR"))
        if r.recognize_google(audio, language="fr-FR") == n2p:
            print("Bien!")
            gp += 1
            print("Llevas", gp, "palabras bien hechas")
            time.sleep(3)
            
        
    except sr.UnknownValueError:
        print("El reconocimiento de voz de Google no pudo entender el audio")
    except sr.RequestError as e:
        print("No se pudieron solicitar resultados del servicio de reconocimiento de voz de Google; {0}".format(e))
    
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("La palabra es", n3p)
        audio = r.listen(source)
    try:
        print("El reconocimiento de voz de Google cree que dijiste " + r.recognize_google(audio, language="fr-FR"))
        if r.recognize_google(audio, language="fr-FR") == n3p:
            print("Ganaste esta dificultad")
            gp += 1
            print("Llevas", gp, "palabras bien hechas")
            if gp == 3:
                print("Bien hecho, principiante")
    except sr.UnknownValueError:
        print("El reconocimiento de voz de Google no pudo entender el audio")
    except sr.RequestError as e:
        print("No se pudieron solicitar resultados del servicio de reconocimiento de voz de Google; {0}".format(e))
if ele == 1:
    n1f = random.choice(facil)
    n2f = random.choice(intermedio)
    n3f = random.choice(dificil)
    print("3")
    time.sleep(1)
    print("2")
    time.sleep(1)
    print("1")
    time.sleep(1)
    print("YA!")

    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("La palabra es", n1f)
        audio = r.listen(source)
    try:
        print("El reconocimiento de voz de Google cree que dijiste " + r.recognize_google(audio, language="fr-FR"))
        if r.recognize_google(audio, language="fr-FR") == n1f:
            print("Bien!")
            gf += 1
            print("Llevas", gf, "palabras bien hechas")
            time.sleep(2)
    except sr.UnknownValueError:
        print("El reconocimiento de voz de Google no pudo entender el audio")
    except sr.RequestError as e:
        print("No se pudieron solicitar resultados del servicio de reconocimiento de voz de Google; {0}".format(e))
    
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("La palabra es", n2f)
        audio = r.listen(source)
    try:
        print("El reconocimiento de voz de Google cree que dijiste " + r.recognize_google(audio, language="fr-FR"))
        if r.recognize_google(audio, language="fr-FR") == n2f:
            print("Bien!")
            gf += 1
            print("Llevas", gf, "palabras bien hechas")
            time.sleep(2)
            
        
    except sr.UnknownValueError:
        print("El reconocimiento de voz de Google no pudo entender el audio")
    except sr.RequestError as e:
        print("No se pudieron solicitar resultados del servicio de reconocimiento de voz de Google; {0}".format(e))
    
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("La palabra es", n3f)
        audio = r.listen(source)
    try:
        print("El reconocimiento de voz de Google cree que dijiste " + r.recognize_google(audio, language="fr-FR"))
        if r.recognize_google(audio, language="fr-FR") == n3f:
            print("Bien!")
            gf += 1
            if gf == 3:
                print("Ganaste esta dificultad")
                cm = input("Quieres continuar(si/no[Solo estan estas 2 opciones, no lo hagas petar])")
                if cm == "si":
                    ele = 2
                    print("Dificultad aumentada, ¡Buena suerte!")
                    time.sleep(3)
        else:
            print("No has acertado las 3 palabras")
    except sr.UnknownValueError:
        print("El reconocimiento de voz de Google no pudo entender el audio")
    except sr.RequestError as e:
        print("No se pudieron solicitar resultados del servicio de reconocimiento de voz de Google; {0}".format(e))
if ele == 2:
    n1m = random.choice(intermedio)
    n2m = random.choice(intermedio)
    n3m = random.choice(dificil)
    print("3")
    time.sleep(1)
    print("2")
    time.sleep(1)
    print("1")
    time.sleep(1)
    print("YA!")
    
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("La palabra es" , n1m)
        audio = r.listen(source)
    try:
        print("El reconocimiento de voz de Google cree que dijiste " + r.recognize_google(audio, language="fr-FR"))
        if r.recognize_google(audio, language="fr-FR") == n1m:
            print("Bien!")
            gm += 1
            print("Llevas", gm, "palabras bien hechas")
            time.sleep(2)
            
            
    except sr.UnknownValueError:
        print("El reconocimiento de voz de Google no pudo entender el audio")
    except sr.RequestError as e:
        print("No se pudieron solicitar resultados del servicio de reconocimiento de voz de Google; {0}".format(e))
    
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("La palabra es", n2m)
        audio = r.listen(source)
    try:
        print("El reconocimiento de voz de Google cree que dijiste " + r.recognize_google(audio, language="fr-FR"))
        if r.recognize_google(audio, language="fr-FR") == n2m:
            print("Bien!")
            gm += 1
            print("Llevas", gm, "palabras bien hechas")
            time.sleep(2)
            
        
    except sr.UnknownValueError:
        print("El reconocimiento de voz de Google no pudo entender el audio")
    except sr.RequestError as e:
        print("No se pudieron solicitar resultados del servicio de reconocimiento de voz de Google; {0}".format(e))
    
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("La palabra es", n3m)
        audio = r.listen(source)
    try:
        print("El reconocimiento de voz de Google cree que dijiste " + r.recognize_google(audio, language="fr-FR"))
        if r.recognize_google(audio, language="fr-FR") == n3m:
            print("Bien!")
            gm += 1
            print("Llevas", gm, "palabras bien hechas")
            if gm == 3:
                print("Ganaste")
                cpfc = input("Quieres continuar(si/no[Solo estan estas 2 opciones, no lo hagas petar])")
                if cpfc == "si":
                    ele = 3
                    print("Dificultad aumentada, ¡Buena suerte!")
                    time.sleep(3)
        else:
            print("No has acertado las 3 palabras")
        
    except sr.UnknownValueError:
        print("El reconocimiento de voz de Google no pudo entender el audio")
    except sr.RequestError as e:
        print("No se pudieron solicitar resultados del servicio de reconocimiento de voz de Google; {0}".format(e))
if ele == 3:
    n1pfc = random.choice(dificil)
    n2pfc = random.choice(dificil)
    n3pfc = random.choice(dificil)
    print("3")
    time.sleep(1)
    print("2")
    time.sleep(1)
    print("1")
    time.sleep(1)
    print("YA!")
    
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("La palabra es" , n1pfc)
        audio = r.listen(source)
    try:
        print("El reconocimiento de voz de Google cree que dijiste " + r.recognize_google(audio, language="fr-FR"))
        if r.recognize_google(audio, language="fr-FR") == n1pfc:
            print("Bien!")
            gpfc += 1
            print("Llevas", gpfc, "palabras bien hechas")
            time.sleep(2)
            
            
    except sr.UnknownValueError:
        print("El reconocimiento de voz de Google no pudo entender el audio")
    except sr.RequestError as e:
        print("No se pudieron solicitar resultados del servicio de reconocimiento de voz de Google; {0}".format(e))
    
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("La palabra es", n2pfc)
        audio = r.listen(source)
    try:
        print("El reconocimiento de voz de Google cree que dijiste " + r.recognize_google(audio, language="fr-FR"))
        if r.recognize_google(audio, language="fr-FR") == n2pfc:
            print("Bien!")
            gpfc += 1
            print("Llevas", gpfc, "palabras bien hechas")
            time.sleep(2)
            
        
    except sr.UnknownValueError:
        print("El reconocimiento de voz de Google no pudo entender el audio")
    except sr.RequestError as e:
        print("No se pudieron solicitar resultados del servicio de reconocimiento de voz de Google; {0}".format(e))
    
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("La palabra es", n3pfc)
        audio = r.listen(source)
    try:
        print("El reconocimiento de voz de Google cree que dijiste " + r.recognize_google(audio, language="fr-FR"))
        if r.recognize_google(audio, language="fr-FR") == n3pfc:
            print("Ganaste")
            gpfc += 1
            print("Llevas", gpfc, "palabras bien hechas")
            
        
    except sr.UnknownValueError:
        print("El reconocimiento de voz de Google no pudo entender el audio")
    except sr.RequestError as e:
        print("No se pudieron solicitar resultados del servicio de reconocimiento de voz de Google; {0}".format(e))
