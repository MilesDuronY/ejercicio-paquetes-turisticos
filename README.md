# Ejercicio: Paquetes Turísticos

En este ejercicio vas a aplicar `Interface`, `Composite` y `Facade` en un
escenario de agencia de viajes.

## Contexto

Una agencia arma paquetes turísticos con distintos tipos de servicios:

- vuelos,
- hoteles,
- tours,
- subpaquetes de experiencias extra.

El sistema necesita representar toda esa estructura como una jerarquía clara y,
además, permitir que el asesor cotice el total y lance una pre-reserva sin
tener que coordinar manualmente cada subsistema.

Ahora aparece una regla adicional de negocio: algunos subpaquetes pueden tener
un descuento porcentual propio. El sistema debe calcular primero el subtotal de
sus hijos y después aplicar el descuento del paquete.

## Qué patrón resuelve cada problema

- `Interface`: da un contrato común a servicios simples y agrupados.
- `Composite`: permite tratar un servicio individual y un paquete completo de la
  misma forma.
- `Facade`: simplifica la cotización y la pre-reserva desde un solo punto.

## Objetivo

Completar `paquetes_turisticos_base.py` para que:

1. los servicios simples calculen su precio,
2. el paquete sume recursivamente sus elementos,
3. la estructura pueda mostrarse de forma jerárquica,
4. el paquete también cuente cuántos servicios reales incluye,
5. el paquete pueda calcular su subtotal y su descuento,
6. una fachada coordine la cotización y la pre-reserva.

## Estructura

```text
ejercicio-paquetes-turisticos/
|-- README.md
`-- ejercicio/
    `-- paquetes_turisticos_base.py
```

## Pasos sugeridos

Sigue estos pasos exactamente en orden. No empieces por la fachada, porque la
fachada depende de que las hojas y el composite ya sepan responder bien.

La idea es trabajar así:

1. primero resuelves las hojas,
2. después resuelves el composite,
3. luego agregas la regla del descuento,
4. después la visualización del árbol,
5. y al final integras todo desde la fachada.

### Paso 1: Entender la estructura antes de programar

Antes de escribir código, ubica estas dos ideas:

- `Vuelo`, `Hotel` y `Tour` son hojas del árbol.
- `PaqueteTuristico` es el nodo compuesto del árbol.

Traducción práctica:

- las hojas representan servicios reales,
- el paquete solo agrupa otros elementos,
- todos responden a la misma interfaz `ElementoPaquete`.

Qué debes observar en el archivo:

- todas las hojas ya tienen un `precio`,
- todas las hojas ya saben mostrarse,
- `PaqueteTuristico` ya tiene la lista `self.elementos`,
- `pre_reservar()` del paquete ya recorre a sus hijos.

### Paso 2: Resolver primero las hojas

Métodos a completar:

- `Vuelo.calcular_precio()`
- `Hotel.calcular_precio()`
- `Tour.calcular_precio()`

Qué debe hacer cada uno:

1. no debe recorrer nada,
2. no debe preguntar tipos,
3. solo debe regresar el precio guardado en el objeto.

Importante:

- Este paso es simple a propósito.
- La meta es que todas las hojas respondan igual aunque representen servicios
  distintos.

Comprobación mental antes de seguir:

- un vuelo con precio `3200` debe regresar `3200`,
- un hotel con precio `4800` debe regresar `4800`,
- un tour con precio `1200` debe regresar `1200`.

### Paso 3: Resolver el conteo simple de servicios en las hojas

Método que debes revisar:

- `contar_servicios()`

En este ejercicio las hojas ya regresan `1`, y eso está bien.

Por qué:

- cada hoja representa exactamente un servicio real,
- un vuelo cuenta como un servicio,
- un hotel cuenta como un servicio,
- un tour cuenta como un servicio.

Lo importante aquí es entender la regla antes de implementarla en el paquete.

### Paso 4: Resolver las agregaciones recursivas del composite

Métodos a completar en `PaqueteTuristico`:

- `subtotal()`
- `contar_servicios()`
- `calcular_precio()`

La idea de `subtotal()` y `contar_servicios()` es la misma:

1. recorrer `self.elementos`,
2. pedir a cada hijo su respuesta,
3. sumar todas las respuestas.

Qué responde cada uno:

- `subtotal()`: suma el precio final de todos los hijos antes del descuento del
  paquete actual.
- `contar_servicios()`: cuenta cuántas hojas reales hay dentro del árbol.
- `calcular_precio()`: toma el subtotal y después aplica el descuento del
  paquete actual.

Pista importante:

- no necesitas preguntar si el hijo es vuelo, hotel, tour o subpaquete,
- todos ya saben responder a esos métodos.

Comprobación mental antes de seguir:

Si un paquete contiene:

- 1 vuelo,
- 1 hotel,
- 1 tour dentro de un subpaquete,

entonces:

- `subtotal()` debe regresar `9800`,
- `descuento_aplicado()` debe regresar `490`,
- `calcular_precio()` debe regresar `9310`,
- `contar_servicios()` debe regresar `4`.

### Paso 5: Aplicar la regla de descuento del paquete

Método que debes revisar:

- `descuento_aplicado()`

Ese método ya está resuelto y te marca la regla de negocio:

1. toma el subtotal del paquete,
2. multiplica por `descuento_porcentaje`,
3. divide entre `100`.

Tu trabajo real está en `calcular_precio()`:

1. llamar `subtotal()`,
2. llamar `descuento_aplicado()`,
3. regresar `subtotal - descuento`.

Importante:

- el descuento de un paquete no debe recalcular a mano el precio de sus hijos,
- primero dejas que cada hijo calcule su precio final,
- después aplicas el descuento del paquete actual.

### Paso 6: Resolver la visualización jerárquica

Método a completar:

- `PaqueteTuristico.mostrar(nivel=0)`

Qué debe hacer:

1. imprimir primero el nombre del paquete actual,
2. usar `nivel` para la indentación,
3. recorrer `self.elementos`,
4. llamar `mostrar(nivel + 1)` en cada hijo.

Importante:

- aquí no se calcula precio,
- aquí no se cuentan servicios,
- este método solo muestra la estructura del árbol.

Comprobación mental antes de seguir:

- el paquete principal debe aparecer al nivel 0,
- los servicios directos deben aparecer un nivel más adentro,
- un subpaquete debe contener sus propios hijos con una indentación adicional.

### Paso 7: Entender qué ya hace el composite en pre-reserva

Antes de completar la fachada, observa este método:

- `PaqueteTuristico.pre_reservar()`

Qué ya resuelve:

1. recorre todos los hijos del paquete,
2. delega la pre-reserva en cada uno,
3. permite que un subpaquete vuelva a recorrer a sus propios hijos.

Este método ya te muestra la idea central de `Composite`:

- tratar hojas y paquetes de la misma forma.

### Paso 8: Integrar todo desde la fachada

Método a completar:

- `CotizacionFacade.cotizar_y_pre_reservar(paquete)`

Hazlo en este orden exacto:

1. imprimir el nombre del paquete que se va a cotizar,
2. llamar `paquete.mostrar()`,
3. llamar `paquete.contar_servicios()` y guardar el resultado,
4. llamar `paquete.subtotal()` y guardar el resultado,
5. llamar `paquete.descuento_aplicado()` y guardar el resultado,
6. llamar `paquete.calcular_precio()` y guardar el resultado,
7. imprimir la cantidad de servicios,
8. imprimir subtotal, descuento y total,
9. imprimir que inicia la pre-reserva,
10. llamar `paquete.pre_reservar(...)` usando los tres subsistemas.

Importante:

- la fachada no debe recalcular precios a mano,
- la fachada no debe recorrer `self.elementos`,
- la fachada debe apoyarse en lo que ya resolvieron las hojas y el composite.

Comprobación mental antes de seguir:

- si el paquete tiene 4 servicios, la fachada debe imprimir
  `Servicios incluidos: 4`,
- si el subtotal es `9800`, la fachada debe imprimir `Subtotal del paquete: $9800`,
- si el descuento es `200`, la fachada debe imprimir `Descuento aplicado: $200`,
- si el total es `9600`, la fachada debe imprimir `Total del paquete: $9600`.

### Paso 9: Ejecutar y revisar el comportamiento final

Cuando termines todo, ejecuta:

```bash
python .\ejercicio\paquetes_turisticos_base.py
```

Debes observar este flujo:

1. primero se imprime el nombre del paquete,
2. luego se muestra la jerarquía completa,
3. después se imprime la cantidad de servicios,
4. después se imprime el subtotal,
5. después se imprime el descuento,
6. después se imprime el total,
7. al final se lanzan las pre-reservas de vuelo, hotel y tour.

## Resultado esperado

La salida debe verse parecida a esto:

```text
Cotizando paquete: Escapada a Mérida
- Paquete: Escapada a Mérida (5% de descuento)
  - Vuelo: CDMX - Mérida ($3200)
  - Hotel: Hotel Centro, 2 noches ($4800)
  - Paquete: Experiencias extra (10% de descuento)
    - Tour: Tour a cenotes ($1200)
    - Tour: Tour gastronómico ($800)
Servicios incluidos: 4
Subtotal del paquete: $9800
Descuento aplicado: $490
Total del paquete: $9310
Iniciando pre-reserva del itinerario...
```

## Ejecución

Desde la raíz del repositorio:

```bash
python .\ejercicio\paquetes_turisticos_base.py
```

Al inicio el archivo lanza `NotImplementedError`. Esa es la pista de que aún
faltan partes por completar.

## Preguntas de reflexión

1. ¿Por qué un paquete debería poder contener otro paquete?
2. ¿Qué pasaría si el asesor tuviera que reservar vuelo, hotel y tour uno por
   uno desde `main()`?
3. ¿Dónde se nota más claramente la utilidad de `Composite` en este escenario?
4. ¿Qué diferencia conceptual hay entre contar nodos del árbol y contar
   servicios reales?
5. ¿Por qué el descuento del paquete debería aplicarse después de calcular el
   subtotal de sus hijos?
