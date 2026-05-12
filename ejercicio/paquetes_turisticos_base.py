from abc import ABC, abstractmethod


class ElementoPaquete(ABC):
    @abstractmethod
    def mostrar(self, nivel: int = 0) -> None:
        pass

    @abstractmethod
    def calcular_precio(self) -> int:
        pass

    @abstractmethod
    def contar_servicios(self) -> int:
        pass

    @abstractmethod
    def pre_reservar(
        self,
        vuelos: "ReservasVuelos",
        hospedajes: "ReservasHospedaje",
        tours: "ReservasTours",
    ) -> None:
        pass


class Vuelo(ElementoPaquete):
    def __init__(self, ruta: str, precio: int) -> None:
        self.ruta = ruta
        self.precio = precio

    def mostrar(self, nivel: int = 0) -> None:
        print(f"{'  ' * nivel}- Vuelo: {self.ruta} (${self.precio})")

    def calcular_precio(self) -> int:
        # TODO: regresar el precio del vuelo.
        raise NotImplementedError("Checkpoint 1: implementa el precio del vuelo.")

    def contar_servicios(self) -> int:
        return 1

    def pre_reservar(
        self,
        vuelos: "ReservasVuelos",
        hospedajes: "ReservasHospedaje",
        tours: "ReservasTours",
    ) -> None:
        vuelos.pre_reservar(self.ruta)


class Hotel(ElementoPaquete):
    def __init__(self, nombre: str, noches: int, precio: int) -> None:
        self.nombre = nombre
        self.noches = noches
        self.precio = precio

    def mostrar(self, nivel: int = 0) -> None:
        print(
            f"{'  ' * nivel}- Hotel: {self.nombre}, {self.noches} noches (${self.precio})"
        )

    def calcular_precio(self) -> int:
        # TODO: regresar el precio del hospedaje.
        raise NotImplementedError("Checkpoint 1: implementa el precio del hotel.")

    def contar_servicios(self) -> int:
        return 1

    def pre_reservar(
        self,
        vuelos: "ReservasVuelos",
        hospedajes: "ReservasHospedaje",
        tours: "ReservasTours",
    ) -> None:
        hospedajes.pre_reservar(self.nombre, self.noches)


class Tour(ElementoPaquete):
    def __init__(self, nombre: str, precio: int) -> None:
        self.nombre = nombre
        self.precio = precio

    def mostrar(self, nivel: int = 0) -> None:
        print(f"{'  ' * nivel}- Tour: {self.nombre} (${self.precio})")

    def calcular_precio(self) -> int:
        # TODO: regresar el precio del tour.
        raise NotImplementedError("Checkpoint 1: implementa el precio del tour.")

    def contar_servicios(self) -> int:
        return 1

    def pre_reservar(
        self,
        vuelos: "ReservasVuelos",
        hospedajes: "ReservasHospedaje",
        tours: "ReservasTours",
    ) -> None:
        tours.pre_reservar(self.nombre)


class PaqueteTuristico(ElementoPaquete):
    def __init__(self, nombre: str, descuento_porcentaje: int = 0) -> None:
        self.nombre = nombre
        self.descuento_porcentaje = descuento_porcentaje
        self.elementos: list[ElementoPaquete] = []

    def agregar(self, elemento: ElementoPaquete) -> None:
        self.elementos.append(elemento)

    def mostrar(self, nivel: int = 0) -> None:
        # TODO: imprimir el nombre del paquete y recorrer a sus hijos.
        raise NotImplementedError("Checkpoint 3: muestra la jerarquia del paquete.")

    def subtotal(self) -> int:
        # TODO: sumar recursivamente el precio de los hijos antes del descuento propio.
        raise NotImplementedError("Checkpoint 2: calcula el subtotal del paquete.")

    def descuento_aplicado(self) -> int:
        return self.subtotal() * self.descuento_porcentaje // 100

    def calcular_precio(self) -> int:
        # TODO: aplicar el descuento del paquete sobre su subtotal.
        raise NotImplementedError("Checkpoint 2: calcula el total final del paquete.")

    def contar_servicios(self) -> int:
        # TODO: contar recursivamente cuantos servicios reales contiene el paquete.
        raise NotImplementedError("Checkpoint 2: cuenta los servicios del paquete.")

    def pre_reservar(
        self,
        vuelos: "ReservasVuelos",
        hospedajes: "ReservasHospedaje",
        tours: "ReservasTours",
    ) -> None:
        for elemento in self.elementos:
            elemento.pre_reservar(vuelos, hospedajes, tours)


class ReservasVuelos:
    def pre_reservar(self, ruta: str) -> None:
        print(f"Pre-reservando vuelo: {ruta}")


class ReservasHospedaje:
    def pre_reservar(self, hotel: str, noches: int) -> None:
        print(f"Pre-reservando hotel: {hotel} por {noches} noches")


class ReservasTours:
    def pre_reservar(self, tour: str) -> None:
        print(f"Pre-reservando tour: {tour}")


class CotizacionFacade:
    def __init__(
        self,
        vuelos: ReservasVuelos,
        hospedajes: ReservasHospedaje,
        tours: ReservasTours,
    ) -> None:
        self.vuelos = vuelos
        self.hospedajes = hospedajes
        self.tours = tours

    def cotizar_y_pre_reservar(self, paquete: PaqueteTuristico) -> None:
        # TODO: mostrar la estructura, calcular el total y coordinar la pre-reserva.
        raise NotImplementedError("Checkpoint 4: completa la fachada de cotizacion.")


def construir_paquete_demo() -> PaqueteTuristico:
    paquete_principal = PaqueteTuristico("Escapada a Merida", descuento_porcentaje=5)
    experiencias_extra = PaqueteTuristico("Experiencias extra", descuento_porcentaje=10)

    paquete_principal.agregar(Vuelo("CDMX - Merida", 3200))
    paquete_principal.agregar(Hotel("Hotel Centro", 2, 4800))
    experiencias_extra.agregar(Tour("Tour a cenotes", 1200))
    experiencias_extra.agregar(Tour("Tour gastronomico", 800))

    paquete_principal.agregar(experiencias_extra)
    return paquete_principal


def main() -> None:
    paquete = construir_paquete_demo()
    fachada = CotizacionFacade(
        ReservasVuelos(),
        ReservasHospedaje(),
        ReservasTours(),
    )
    fachada.cotizar_y_pre_reservar(paquete)


if __name__ == "__main__":
    main()
