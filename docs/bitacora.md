# Bitácora de sesiones

## Etapa 4 — Consola, referencia persistente e índice

**Fecha:** 2026-11-27
**Sesión:** 4
**Archivos:** firmware/config.py, firmware/turbidity.py, firmware/main.py, tests/test_turbidity.py, README.md, docs/bitacora.md
**Descripción:** `main.py` pasa a bucle de comandos por USB: `c` calibra (mediana de V_adc en voltios guardada en `ref.txt`, solo si el rango es válido), `m` mide (V_adc, V_sensor, dispersión en mV, estado, índice y categoría), `r` hace lectura cruda sin referencia ni índice, `h` ayuda y `q` sale. Prioridad de mensajes en la nueva función pura `turbidity.evaluar()`: rango → CALIBRAR → REPETIR REFERENCIA → índice/categoría. La referencia se relee desde el archivo en cada medición; archivo ausente o inválido equivale a sin referencia. La OLED usa I2C(0, sda=Pin(8), scl=Pin(9), freq=20000) y `show(True)`; ante `OSError` avisa por consola, sigue funcionando y reintenta la pantalla en la próxima actualización. El driver `sh1106.py` y los pines no se modificaron.
**Pruebas:** `python -m unittest discover -s tests -v` → 35 ran, 35 OK. Además `python -m py_compile` de config.py, turbidity.py y main.py sin errores. Nada de esto ejecuta firmware en el ESP32.
**Verificación pendiente en hardware:** pegar la salida real de `c`, `m` y `r`, incluido el comportamiento ante desconexión intermitente de la OLED. Sin datos nuevos de V_adc ni del puerto serie.

## Etapa 3 — Pantalla OLED (integrada en la etapa 4)

**Fecha:** 2026-11-25
**Sesión:** 3
**Archivos:** firmware/main.py (I2C y SH1106 128x64 @ 0x3C, driver sh1106.py sin modificar)
**Descripción:** Se agregó I2C y visualización en el OLED. El usuario informó que la pantalla funciona en la placa con `I2C(0, sda=Pin(8), scl=Pin(9), freq=20000)` y `firmware/sh1106.py`; el `freq=400000` inicial se corrigió a 20000 en la etapa 4. Se quitó el `scan()` obligatorio y se hizo la pantalla tolerante a `OSError` con reintento.
**Verificación pendiente en hardware:** pegar la salida del firmware integrado para confirmar legibilidad y que los valores coinciden con la etapa 2. No se han inventado mediciones ni salidas de I2C.

## Etapa 2 — Lectura del ADC

**Resultado en hardware (USB, sensor sin alimentar):** V_adc 0.003 V, V_sensor 0.006 V, dispersión 3.0 mV, estado REVISAR SENSOR.
**Falta probar:** con el sensor alimentado (cualquier cambio se confirma entonces).

**Fecha:** 2026-11-25
**Sesión:** 2
**Archivos creados:** firmware/main.py
**Descripción:** ADC en GPIO3 (ATTN_11DB, read_uv()), 100 muestras a 10 ms con mediana; muestra por consola: V_adc, V_sensor (divisor R1=10000, R2=20000), dispersión (mV, max−min) y estado de rango (FUERA DE RANGO >2.45 V; REVISAR SENSOR <0.15 V).
**Pruebas:** `python3 -m unittest discover -s tests -v` → 27 ran, 27 OK (sin ejecutar firmware en el ESP32: no disponible).
**Verificación pendiente en hardware:** correr en el ESP32-C3 y comprobar V_adc en rangos esperados (ver AGENTS.md). Datos reales pendientes: puerto COM y voltaje medido.

## Etapa 1 — Cálculos y pruebas en el PC

**Fecha:** 2026-11-25
**Sesión:** 1
**Archivos creados:** firmware/config.py, firmware/turbidity.py, tests/test_turbidity.py
**Resistencias:** R1 = 10000, R2 = 20000 (firmware/config.py).
**Descripción:** Cálculos puros sin importar machine: divisor (V_sensor = V_adc·(R1+R2)/R2), mediana, dispersión (max−min), índice (V_ref − V_muestra)/V_ref×100 limitado a [0,100], categorías provisorias (SIMILAR A REF <5, BAJA 5–<20, MEDIA 20–<50, ALTA ≥50), status_rango (FUERA DE RANGO >2.45 V; REVISAR SENSOR <0.15 V) y excede_referencia (muestra >5 % sobre la referencia).
**Corrección previa (sesión 1b):** sin statistics; mediana() con sorted() y ValueError en lista vacía; prueba agregada.
**Pruebas:** `python3 -m unittest discover -s tests -v` → 27 ran, 27 OK.
**Verificación:** Resultados esperados según AGENTS.md; incluye límites exactos 5, 20 y 50 %, referencia ausente o cero (índice None, categoría CALIBRAR), mediana vacía (ValueError) y lecturas fuera de rango. Compatible con MicroPython (sin sorted() del módulo statistics). No hay uso de hardware en esta etapa; pendiente confirmación de V_adc real en la etapa 2.
