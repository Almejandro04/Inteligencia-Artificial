contador = 0
consumo_total = 0

def accion (opcion, diccionario, consumo):
    
    contador = 0
    estado_cuarto_L = diccionario.get("Left")
    estado_cuarto_R = diccionario.get("Right")
    estado_robot = diccionario.get("Robot")
    consumo_temporal = consumo
    
    match opcion:
        case 1:
            if estado_cuarto_L == "D" and estado_robot == "L":
                print("Limpiando cuarto...")
                diccionario["Left"] = "C"
                consumo_temporal += 1
                consumo = consumo_temporal
            elif estado_cuarto_R == "D" and estado_robot == "R":
                print("Limpiando cuarto...")
                diccionario["Right"] = "C"
                consumo_temporal += 1
                consumo = consumo_temporal
            else:
                print("Habitacion ya aspirada")
        case 2:
            if estado_robot == "R":
                print("El robot se esta moviendo a la izquierda...")
                diccionario["Robot"] = "L"
                consumo_temporal += 1
                consumo = consumo_temporal
            else:
                print("El robot ya esta en el lado izquierdo")
        case 3:
            if estado_robot == "L":
                print("El robot se esta moviendo a la derecha...")
                diccionario["Robot"] = "R"
                consumo_temporal += 1
                consumo = consumo_temporal
            else:
                print("El robot ya esta en el lado derecho")
        case 4:
            if estado_cuarto_L == "C" and estado_cuarto_R == "C":
                print(f"Consumo final del robot: {consumo_temporal}")
                print("El robot se va a apagar")
                contador = 1
            else:
                print("La casa aun no esta totalmente limpia")
                
    return contador, consumo_temporal
            
        
inicio_robot = input("Ingrese la posicion inicial del robot L-Left o R-Right: ")
cuarto_L = input ("Ingrese el estado de limpieza de L, C-Clean o D-Dirty: ")
cuarto_R = input ("Ingrese el estado de limpieza de R, C-Clean o D-Dirty: ")

estado_escenario = {
    
    "Left" : cuarto_L,
    "Right" : cuarto_R,
    "Robot" : inicio_robot
    
}


while contador != 1:
    print()
    print("ESTADO ACTUAL DEL ESCENARIO")
    for clave, valor in estado_escenario.items():
        print(f"{clave}: {valor}")

    
    print("""
    1. Aspirar
    2. Moverse a L
    3. Moverse a R
    4. Detener robot
          """)
    
    
    opcion = int(input("Ingrese el numero de la opcion a realizar: "))
    contador, consumo_total = accion(opcion, estado_escenario, consumo_total)
