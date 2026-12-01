# Pruebas, fallas y limitaciones

## Requerimientos y resultado

| Requerimiento | Criterio de aceptación | Resultado | ¿Cumple? |
|---|---|---|---|
| Clasificar según el índice | Pruebas de límites 5, 20 y 50 % en `OK` | Pruebas en PC en `OK` (27/11) | Sí, solo la lógica |
| No aceptar lecturas inválidas | Sin señal: `REVISAR SENSOR` y no guarda referencia | Observado en el ESP32 (27/11) | Sí |
| Mostrar información en OLED | Texto legible | Observado; contacto intermitente | Parcial |
| Adquirir la señal del sensor | Lectura estable (variación < 50 mV) | 2,595-2,597 V en 30 lecturas (28/11); no se sostuvo | Parcial |
| Calibrar y medir muestras | `c` con agua y `m` con muestra entregan índice | Sin mediciones válidas | No |

El criterio de 50 mV se fijó durante las pruebas.

## Registro: sensor, 28/11

Hueco del sensor libre, D1 puenteado, 30 lecturas separadas 1 s, lectura directa de GPIO3
(una conversión por línea, sin el programa principal).
Valores: entre 2,595 y 2,597 V. Equivale a unos 3,9 V a la salida del sensor.
Ese valor supera el límite de 2,45 V, así que el programa lo marcaría `FUERA DE RANGO`.

## Registro: consola sin sensor alimentado, 27/11

```
> r
V_adc (V): 0.003
V_sensor (V): 0.004
dispersion (mV): 5.0
estado: REVISAR SENSOR
> c
V_adc (V): 0.003
V_sensor (V): 0.004
dispersion (mV): 6.0
estado: REVISAR SENSOR
Referencia no guardada: REVISAR SENSOR
```

## Fallas encontradas

| Falla | Cómo se detectó | Qué se hizo | Estado |
|---|---|---|---|
| Lados del ESP32 invertidos respecto del diseño | Revisión del montaje | Se volvió a soldar | Corregido |
| D1 deja el sensor sin energía con solo USB | Lectura cercana a 0 V y revisión de pistas | Puente temporal en D1 | Solución provisoria |
| Cables del sensor en orden incorrecto | Comparación de las letras del sensor con las pistas | Se reordenaron antes de energizar | Corregido |
| OLED sin respuesta (`ENODEV`, `ETIMEDOUT`) | Escaneo I2C y prueba directa con cables | Se resoldó | Intermitente |
| Señal que aparece al presionar el ESP32 | Lectura en vivo del ADC | Se resoldó | Intermitente |
| Reinicios `Brownout detector was triggered` (30/11) | Consola | Se desconectó; se midió continuidad | Causa no determinada |

## Limitaciones

- No hay mediciones de agua ni de muestras; las categorías no están validadas.
- El índice es relativo al agua de referencia. No son NTU: faltan patrones o un turbidímetro.
- No determina potabilidad.
- Con R2 = 20 kΩ la señal puede superar el rango útil del ADC. Propuesta: 20 kΩ en paralelo con R2 y cambiar `R2` en `config.py`.
- Medir en tubos de 6 mm no es el uso original del sensor; la posición y el tubo afectan la lectura.
- La luz ambiente, las burbujas y la decantación de la tierra pueden alterar el resultado.
- PCB: J1 no está incorporado; faltan serigrafía, DRC con reglas de 0,8 mm y archivos de fabricación (según la Parte II; actualizar si cambió).

## Trabajo siguiente

1. Reemplazar o resoldar las bases y buscar la causa de la caída de voltaje.
2. Agregar la entrada de 5 V (J1) para no puentear D1.
3. Ajustar el divisor y verificar con multímetro.
4. Hacer un portamuestras fijo y opaco.
5. Calibrar y medir la serie de muestras con 5 repeticiones.
