# Proyecto: fotómetro de turbidez (Grupo 1)

## Objetivo
Firmware que mide turbidez relativa a un agua de referencia y la muestra en OLED.
Prototipo didáctico. No determina potabilidad ni entrega NTU.

## Tecnología
- MicroPython (build ESP32_GENERIC_C3) en ESP32-C3 SuperMini.
- Pruebas en el PC con Python 3 y unittest, dentro de .venv.
- Herramientas: esptool y mpremote.
- Driver OLED SH1106: robert-hh/SH1106 (sh1106.py). Es la única dependencia externa.
- Consultar antes de agregar cualquier otra dependencia.

## Hardware (no cambiar sin consultar)
- Señal del sensor: GPIO3 (ADC1), atenuación ADC.ATTN_11DB, leer con read_uv().
- I2C: SDA = GPIO8, SCL = GPIO9. OLED SH1106 128x64, dirección 0x3C.
- Divisor: V_sensor = V_adc * (R1 + R2) / R2.
- R1 y R2 son constantes en config.py: R1 = 10000, R2 = 20000.
- El sensor se alimenta desde el riel de 5 V externo. El USB solo NO lo alimenta (diodo D1).
- No usar el botón BOOT: comparte GPIO9 con SCL.

## Archivos previstos
- firmware/config.py: pines, resistencias, umbrales.
- firmware/turbidity.py: cálculos puros, sin importar machine.
- firmware/main.py: ADC, OLED y comandos por USB.
- firmware/sh1106.py: driver de terceros, sin modificar.
- tests/test_turbidity.py: pruebas unittest.
- docs/bitacora.md: registro de sesiones y mediciones.
- README.md: conexión, instalación, uso y limitaciones.

## Medición
- Cada lectura: 100 muestras separadas 10 ms; usar la mediana.
- Informar también la dispersión (máximo - mínimo) en mV.
- Índice (%) = (V_ref - V_muestra) / V_ref * 100, limitado entre 0 y 100.
- Categorías provisorias: <5 SIMILAR A REF; 5 a <20 BAJA; 20 a <50 MEDIA; >=50 ALTA.
- Sin referencia válida: mostrar "CALIBRAR" y no clasificar.
- V_adc > 2.45 V: "FUERA DE RANGO". V_adc < 0.15 V: "REVISAR SENSOR".
- Si la muestra supera a la referencia en más de 5 %: "REPETIR REFERENCIA".
- Guardar la referencia en un archivo del ESP32.
- Comandos por consola serie: c = calibrar, m = medir, r = leer voltaje crudo.

## Trabajo y validación
- Proponer un plan antes de editar. Implementar una etapa a la vez.
- Pruebas: python -m unittest discover -s tests -v
- No inventar mediciones ni decir que algo funciona en hardware sin salida real del equipo.
- Si falta un dato (puerto COM, voltaje medido), preguntarlo.
- Actualizar docs/bitacora.md al cerrar cada etapa.
- No hacer push ni borrar archivos sin indicación.
