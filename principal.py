usuarios_servicio = []
usuarios_sistema = []
nuevo_usuario = {}
opcion2 = ""
import random

def menu_principal():
    
    while True:
        print("\n--- EEPPMM ---")
        print("1. Registro Usuario")
        print("2. Login Usuario")
        print("3. Salir")
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            registrar_usuario()
        elif opcion == "2":
            login_usuario()
        elif opcion == "3":
            print("Gracias por usar el sistema. Adiós!")
            break
        else:
            print("Opción invalida")

def registrar_usuario():
    print("\n--- REGISTRO DE USUARIO ---")
    correo = input("Ingrese correo: ")
    password = input("Ingrese contraseña: ")
    
    nuevo_usuario = {
        "correo": correo,
        "password": password
    }
    usuarios_sistema.append(nuevo_usuario)
    print("Registro exitoso!")

def login_usuario():
    print("\n--- LOGIN DE SISTEMA ---")
    intentos = 3
    while intentos > 0:
        correo = input("Correo: ")
        password = input("Contraseña: ")
        
        # Buscar usuario en la lista
        acceso_concedido = False
        for u in usuarios_sistema:
            if u["correo"] == correo and u["password"] == password:
                acceso_concedido = True
                break
        
        if acceso_concedido:
            print("✨ Login exitoso")
            menu_gestion_usuarios() # Entra al menú de datos
            return
        else:
            intentos -= 1
            if intentos > 0:
                print(f"❌ Credenciales incorrectas. Intentos restantes: {intentos}")
            else:
                print("🚫 Cuenta bloqueada temporalmente.")
                exit() # Finaliza el programa según requisito
    
    
def menu_gestion_usuarios():

    while opcion2 != "3":
        print("\n--- EEPPMM ---")
        print("1. Registro Usuarios del Servicio")
        print("2. Mostrar Usuarios del Servicio (menor a mayor consumo)")
        print("3. Salir")
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            gestion_usuarios()
        elif opcion == "2":
            print("\n--- USUARIOS ORDENADOS POR CONSUMO TOTAL ---")
            print(usuarios_servicio)
        elif opcion == "3":
            print("Gracias por usar el sistema de gestión de usuarios del servicio")
            break
        else:
            print("Opción invalida")

def gestion_usuarios():
    for _ in range(2):
        print("\n--- REGISTRO DE USUARIOS DEL SERVICIO ---")
        print(f"Registro {_+1}")
        usuario = {}
        usuario["id"]=int(input("id: "))
        usuario["nombre"]=str(input("nombre: "))
        usuario["documento"]=str(input("documento: "))
        usuario["estrato"]=random.randint(1, 6)
        usuario["consumoEnergetico"]=generar_consumos_aleatorios()
        usuario["estado"]=random.choice(["ACTIVO", "SUSPENDIDO"])
        usuarios_servicio.append(usuario)
    return usuarios_servicio

    

def generar_consumos_aleatorios(): 
    consumos = []
    for i in range(30):
        consumo = random.randint(70, 350)
        consumos.append(consumo)
    return consumos

if __name__ == "__main__":
    menu_principal()