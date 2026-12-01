# Fotómetro portátil de turbidez relativa

Electrónica para Ingeniería Biomédica, Universidad del Desarrollo. Prof. Wladimir Araya.
Grupo 1: Matilde Bussinger, Antonia Freyre, Francisca Simpson.

**Versión presentada:** etiqueta `v1.0-defensa`

Prototipo didáctico que compara la señal de un sensor de turbidez con una referencia de agua limpia.
**No entrega NTU ni determina si el agua es potable.**

## Estado

| Parte | Estado |
|---|---|
| Cálculos y clasificación (`turbidity.py`) | Probados en PC con `unittest` |
| Consola por USB (`h`, `r`, `m`, `c`, `q`) | Probada en el ESP32 sin sensor alimentado |
| Pantalla OLED | Mostró mensajes; contacto intermitente en la placa |
| Lectura del sensor | 2,595-2,597 V durante 30 lecturas (28/11); después, intermitente |
| Calibración con agua y medición de muestras | **No verificada** |
| PCB | Fabricada, con contacto intermitente y reinicios por caída de voltaje (30/11) |

Detalle en [docs/pruebas_y_fallas.md](docs/pruebas_y_fallas.md) y [docs/bitacora.md](docs/bitacora.md).

## Arquitectura

```mermaid
flowchart LR
  M[Muestra] --> S[Sensor de turbidez<br>5 V, salida analógica]
  S --> D[Divisor 10k / 20k<br>+ 100 nF]
  D -->|GPIO3 ADC| E[ESP32-C3<br>MicroPython]
  E -->|I2C GPIO8 SDA, GPIO9 SCL| O[OLED SH1106]
  E <-->|USB serie| P[PC: órdenes y registro]
```

- Firmware: [firmware/](firmware/)
- Pruebas: [tests/](tests/)
- Electrónica: [electronica/](electronica/)
- Software: el sistema funciona sin una aplicación externa ([software/](software/)).

## Conexión

| Señal | ESP32-C3 SuperMini |
|---|---|
| Sensor, salida (a través del divisor) | GPIO3 |
| OLED VCC / GND | 3.3 / G |
| OLED SCK (SCL) / SDA | GPIO9 / GPIO8 |
| Sensor V / G | riel de 5 V / G |

`V_sensor = V_adc * (R1 + R2) / R2`, con R1 = 10 kΩ y R2 = 20 kΩ.

El diodo D1 impide que los 5 V del USB lleguen al sensor. Para las pruebas se puenteó D1 y se alimentó
el sensor desde el USB. Con el puente puesto no se debe conectar otra fuente.

## Firmware

Placa ESP32-C3 SuperMini. MicroPython v1.29.0 (`ESP32_GENERIC_C3`). Herramientas: `esptool` y `mpremote`.
Dependencia externa: `sh1106.py` de https://github.com/robert-hh/SH1106

No requiere compilación. En macOS, desde la raíz del repositorio:

```
python3 -m venv .venv
source .venv/bin/activate
python -m pip install esptool mpremote
esptool --port /dev/cu.usbmodemXXXX erase-flash
esptool --port /dev/cu.usbmodemXXXX --baud 460800 write-flash 0 ESP32_GENERIC_C3-20260824-v1.29.0.bin
mpremote cp firmware/config.py firmware/turbidity.py firmware/sh1106.py firmware/main.py :
mpremote reset
mpremote repl
```

Configuración (pines, resistencias, umbrales): `firmware/config.py`.

## Comprobación inicial

1. Al abrir la consola, `h` muestra la ayuda.
2. Sin señal del sensor (GPIO3 a G), `r` y `m` indican `REVISAR SENSOR` y `c` no guarda la referencia.
3. Pruebas en el PC: `python -m unittest discover -s tests -v` (deben terminar en `OK`).

## Funcionamiento previsto

100 muestras separadas 10 ms; se usa la mediana.
`índice (%) = (V_ref - V_muestra) / V_ref * 100`, limitado entre 0 y 100.

| Índice | Categoría (provisoria) |
|---|---|
| < 5 % | SIMILAR A REF |
| 5 a < 20 % | BAJA |
| 20 a < 50 % | MEDIA |
| >= 50 % | ALTA |

Mensajes: `FUERA DE RANGO` (V_adc > 2,45 V), `REVISAR SENSOR` (V_adc < 0,15 V), `CALIBRAR`,
`REPETIR REFERENCIA`.

## Uso de inteligencia artificial

OpenCode se usó como agente para generar el firmware y las pruebas, revisados por el equipo.
Claude se usó como apoyo para el diagnóstico, las instrucciones y esta documentación.
