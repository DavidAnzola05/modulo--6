personasDAAC = []
id_actualDAAC = 1

def crear_personaDAAC(nombreDAAC, edadDAAC, emailDAAC):
    global id_actualDAAC
    personaDAAC = {
        "id": id_actualDAAC,
        "nombre": nombreDAAC,
        "edad": edadDAAC,
        "email": emailDAAC
    }
    personasDAAC.append(personaDAAC)
    id_actualDAAC += 1
    return personaDAAC

def leer_personasDAAC():
    return personasDAAC

def leer_personaDAAC(id_buscarDAAC):
    for pDAAC in personasDAAC:
        if pDAAC["id"] == id_buscarDAAC:
            return pDAAC
    return None

def actualizar_personaDAAC(id_buscarDAAC, nombreDAAC=None, edadDAAC=None, emailDAAC=None):
    for pDAAC in personasDAAC:
        if pDAAC["id"] == id_buscarDAAC:
            if nombreDAAC is not None:
                pDAAC["nombre"] = nombreDAAC
            if edadDAAC is not None:
                pDAAC["edad"] = edadDAAC
            if emailDAAC is not None:
                pDAAC["email"] = emailDAAC
            return pDAAC
    return None

def eliminar_personaDAAC(id_buscarDAAC):
    for pDAAC in personasDAAC:
        if pDAAC["id"] == id_buscarDAAC:
            personasDAAC.remove(pDAAC)
            return True
    return False

if __name__ == "__main__":
    print("=== CREAR PERSONAS ===")
    crear_personaDAAC("Juan", 25, "juan@mail.com")
    crear_personaDAAC("Ana", 30, "ana@mail.com")
    print(leer_personasDAAC())

    print("\n=== LEER PERSONA ID 1 ===")
    print(leer_personaDAAC(1))

    print("\n=== ACTUALIZAR PERSONA ID 2 ===")
    actualizar_personaDAAC(2, edadDAAC=31)
    print(leer_personaDAAC(2))

    print("\n=== ELIMINAR PERSONA ID 1 ===")
    eliminar_personaDAAC(1)
    print(leer_personasDAAC())
