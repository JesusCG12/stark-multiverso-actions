# STARK MULTIVERSO
# Sistema de gestión de héroes

universos = {
    "Tierra-616": ["Iron Man", "Thor", "Hulk"],
    "Tierra-838": ["Doctor Strange", "Capitana Marvel"],
    "Tierra-199999": ["Spider-Man", "Ant-Man"],
    "Tierra-120703": ["Spider-Man", "Gwen Stacy"],
    "Tierra-Asgard": ["Thor", "Loki", "Valkyrie"],
    "Tierra-Arácnida": ["Miles Morales", "Spider-Gwen"],
    "Tierra-Mística": ["Doctor Strange", "Wong", "Clea"]
}


def obtener_heroes(universo):
    """Devuelve los héroes de un universo."""
    return universos.get(universo, [])


def contar_heroes(universo):
    """Cuenta cuántos héroes tiene un universo."""
    return len(obtener_heroes(universo))


def agregar_heroe(universo, heroe):
    """Incorpora un héroe a un universo."""
    if universo not in universos:
        universos[universo] = []

    if heroe not in universos[universo]:
        universos[universo].append(heroe)

    return universos[universo]


def existe_heroe(universo, heroe):
    """Comprueba si un héroe existe en un universo."""
    return heroe in obtener_heroes(universo)


def transferir_heroe(origen, destino, heroe):
    """Traslada un héroe de un universo a otro.

    Devuelve True si el traslado se realiza y False si no es posible
    (universo inexistente o héroe ausente en el origen). Si el héroe ya
    estaba en el destino no se duplica.
    """
    if origen not in universos or destino not in universos:
        return False

    if heroe not in universos[origen]:
        return False

    universos[origen].remove(heroe)

    if heroe not in universos[destino]:
        universos[destino].append(heroe)

    return True


if __name__ == "__main__":
    print("=== SISTEMA STARK MULTIVERSO ===")

    for nombre in universos:
        print(f"{nombre}: {contar_heroes(nombre)} héroes")
