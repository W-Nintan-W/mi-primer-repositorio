from time import sleep
from random import randint

print("1684. Las sombras se han extendido sobre Valaquia.")
sleep(2)
print("El terror acecha. La figura de un ente nocturno se ha posado en las bocas del pueblo.")
sleep(2)
print("Mujeres y niños han comenzado a desaparecer. El demonio ha hecho de la oscuridad su campo de caza.")
print("-"*100) 
sleep(2)
print("Una figura se divisa a lo lejos.")
sleep(1)
print("Desde el oriente trae un resplandor que promete acabar con el mal encarnado.")
sleep(2)
print("El cazador de cazadores.")
sleep(2)
print("La bestia te mira fijamente y arrermete contra ti:")
print("-"*100) 
sleep(3)

vida_jugador=100
vida_cpu=100
dado_jugador=20
dado_cpu=10
tirada_minima_1=2
tirada_minima_2=9
tirada_minima_3=15
tirada_minima_4=19
opcion=1



#print(f"Vida de jugador: {vida_jugador} puntos \t \t Vida enemiga {vida_cpu} puntos.")

while True:
    
    print(f"\nVida jugador: {vida_jugador} puntos\t\t\tVida Enemigo: {vida_cpu} puntos\n")
    print("Menú principal:")
    print("1. Plegaria")
    print("2. Crucifijo")
    print("3. Estaca al corazón")
    print("4. Destierro\n")
    opcion=int(input("Escoge un ataque (1-4): "))

    match opcion:
        case 1:
            tirada=randint(1,dado_jugador)
            if tirada>=tirada_minima_1:
                daño=5
                vida_cpu-=daño
                print("-"*100)
                print("La criatura se retuerce. De sus orejas brota sangre espesa.")
                sleep(1)
                print(f"Has realizado {daño} puntos de daño")

            else:
                print("-"*100)
                print("La criatura emite un grito de ultratumbra que interrumpe tu rezo.")
                sleep(2)
                print("Tu ataque ha fallado")
        case 2:
            tirada=randint(1, dado_jugador)
            if tirada>=tirada_minima_2:
                daño=15
                vida_cpu-=daño
                print("-"*100)
                print("Quemaduras con forma de cruz aparecen sobre la piel del vástago infernal")
                sleep(1)
                print(f"Has realizado {daño} puntos de daño")
            else:
                print("-"*100)
                print("El crucifijo tiene un poder nulo sobre bestia.\nEl demonio escupe un insulto en una lengua muerta.")
                sleep(2)
                print("Tu ataque ha fallado")
        case 3:
            tirada=randint(1, dado_jugador)
            if tirada>= tirada_minima_3:
                daño=25
                vida_cpu-=daño
                print("-"*100)
                print("La criatura chilla de dolor por la estaca que acabas de enterrar en su putrido corazón.")
                sleep(2)
                print(f"Has realizado {daño} puntos de daño")
            else:
                print("-"*100)
                print("La piel escamosa del demonio se endurece y rompe tu estaca...")
                sleep(2)
                print("Tu ataque ha fallado")
        case 4:
            tirada=randint(1, dado_jugador)
            if tirada>= tirada_minima_4:
                daño=80
                vida_cpu-=daño
                print("-"*100)
                print("Un hedor se apodera del ambiente. Uno de sus miembros se desintegra.\n La criatura gime de dolor.")
                sleep(1)
                print(f"Has realizado {daño} puntos de daño")
            else:
                print("-"*100)
                print("El conjuro tiene efecto nulo sobre la entidad...")
                sleep(1)
                print("Enfurecido, el demonio carga contra ti.")
        case _:
            print("Opcion no valida\nPierdes un turno")

    sleep (1)
    if vida_cpu <= 0:
            print("Has resistido hasta el amanecer.")
            sleep(2)
            print("Tu esfuerzo no ha sido en vano.")
            sleep(2)
            print("El demonio ha muerto")
            print ("======HAZ SALVADO A VALAQUIA======")
            break

    tirada_cpu = randint(1, dado_cpu)
    sleep(1)
    if tirada_cpu >= 10:
        print("-"*100)
        print("La bestia te da un zarpazo que penetra tu armadura")
        daño = 20
        vida_jugador -= daño
        sleep(1)
        print(f"Has recibido {daño} puntos de daño")
        sleep(2)
        print(f"Tu vida actual es de {vida_jugador} puntos")
        print("-"*100+"\n")
    elif tirada_cpu >= 6:
        print("-"*100)
        sleep(2)
        print("La bestia se materializa a tus espaldas y ataca")
        daño = 10
        vida_jugador -= daño
        sleep(1)
        print(f"Has recibido {daño} puntos de daño")
        sleep(2)
        print(f"Tu vida actual es de {vida_jugador} puntos")
        print("-"*100+"\n")
    elif tirada_cpu >= 3:
        print("-"*100)
        sleep(2)
        print("La bestia da un fuerte alarido que perturba tu mente")
        daño = 5
        vida_jugador -= daño
        sleep(1)
        print(f"Has recibido {daño} puntos de daño")
        sleep(2)
        print(f"Tu vida actual es de {vida_jugador} puntos")
        print("-"*100+"\n")
    else:
        print("-"*100)
        sleep(2)
        print("Un potente rayo de luz interrumpe su ataque. La bestia ha fallado.")
        print("-"*100+"\n")
        sleep(3)
    if vida_jugador <= 0:
        sleep(2)
        print("Sientes como lentamente tu conciencia desvanece...")
        sleep(2)
        print("Diste lo mejor de ti.")
        print("Aunque no fue suficiente...")
        sleep(2)
        print("======VALAQUIA SUCUMBE ANTE EL ENTE DEMONIACO======")
        sleep(1)
        print("======FIN DEL JUEGO======")
        break

        
