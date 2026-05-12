import io
import sys
from contextlib import redirect_stdout
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent))

import paquetes_turisticos_solucion as modulo


def test_vuelo_calcula_su_precio() -> None:
    vuelo = modulo.Vuelo("CDMX - Merida", 3200)
    assert vuelo.calcular_precio() == 3200


def test_paquete_anidado_suma_todos_los_elementos() -> None:
    paquete = modulo.PaqueteTuristico("Escapada")
    extras = modulo.PaqueteTuristico("Extras", descuento_porcentaje=10)
    paquete.agregar(modulo.Vuelo("CDMX - Merida", 3200))
    extras.agregar(modulo.Hotel("Hotel Centro", 2, 4800))
    extras.agregar(modulo.Tour("Tour a cenotes", 1200))
    paquete.agregar(extras)

    assert paquete.subtotal() == 7520
    assert paquete.calcular_precio() == 7520
    assert extras.subtotal() == 6000
    assert extras.descuento_aplicado() == 600
    assert extras.calcular_precio() == 5400
    assert paquete.contar_servicios() == 3


def test_paquete_demo_aplica_descuento_del_subpaquete() -> None:
    paquete = modulo.construir_paquete_demo()

    assert paquete.subtotal() == 9800
    assert paquete.descuento_aplicado() == 490
    assert paquete.calcular_precio() == 9310
    assert paquete.contar_servicios() == 4


def test_facade_muestra_total_y_pre_reserva() -> None:
    paquete = modulo.PaqueteTuristico("Escapada", descuento_porcentaje=5)
    paquete.agregar(modulo.Vuelo("CDMX - Merida", 3200))
    paquete.agregar(modulo.Hotel("Hotel Centro", 2, 4800))
    extras = modulo.PaqueteTuristico("Extras", descuento_porcentaje=10)
    extras.agregar(modulo.Tour("Tour a cenotes", 1200))
    extras.agregar(modulo.Tour("Tour gastronomico", 800))
    paquete.agregar(extras)
    fachada = modulo.CotizacionFacade(
        modulo.ReservasVuelos(),
        modulo.ReservasHospedaje(),
        modulo.ReservasTours(),
    )
    salida = io.StringIO()

    with redirect_stdout(salida):
        fachada.cotizar_y_pre_reservar(paquete)

    texto = salida.getvalue()
    assert "Servicios incluidos: 4" in texto
    assert "Subtotal del paquete: $9800" in texto
    assert "Descuento aplicado: $490" in texto
    assert "Total del paquete: $9310" in texto
    assert "Pre-reservando vuelo: CDMX - Merida" in texto
    assert "Pre-reservando hotel: Hotel Centro por 2 noches" in texto
