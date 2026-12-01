# Mi idea: fotómetro portátil de turbidez

Somos el Grupo 1 de Electrónica Biomédica y queremos que nuestro fotómetro funcione. Un módulo sensor de turbidez mira cuánta luz atraviesa el agua y entrega un voltaje: mientras más turbia está el agua, menor es el voltaje.

## Qué tenemos
- ESP32-C3 SuperMini.
- Sensor de turbidez (marcado "202111224"), alimentado con 5 V, salida analógica de 0 a 4,5 V.
- Pantalla OLED 1,3" SH1106 por I2C (dirección 0x3C), alimentada con 3,3 V.
- Señal del sensor por un divisor R1 (serie) y R2 (a GND), con 100 nF, hacia IO3.
- SDA en IO8, SCL en IO9, con resistencias pull-up de 4,7 kOhm a 3,3 V.
- Entrada externa de 5 V con diodo 1N5819 hacia el pin 5V del ESP32.

## Qué queremos que haga
1. Medir primero un agua de referencia limpia y guardar ese valor.
2. Medir una muestra y compararla con la referencia.
3. Mostrar en la pantalla: voltaje del sensor, índice de turbidez relativo (%) y una categoría.
4. Avisar si falta calibrar o si la lectura no es válida.
5. Manejarlo desde el computador por USB: una tecla para calibrar y otra para medir.

## Cómo clasificamos
Índice relativo (%) = (V_referencia - V_muestra) / V_referencia x 100

Categorías PROVISORIAS (se ajustan con nuestras mediciones):
- Menor que 5 %: SIMILAR A REF.
- De 5 % a menos de 20 %: TURBIDEZ BAJA
- De 20 % a menos de 50 %: TURBIDEZ MEDIA
- 50 % o más: TURBIDEZ ALTA

## Lo que NO queremos afirmar
- No decimos que el agua es "potable": eso requiere otros análisis (por ejemplo, microbiológicos y químicos).
- El porcentaje no es una unidad oficial y no son NTU. Solo hablaremos de NTU si calibramos con patrones o contra un turbidímetro.

## Programación
Queremos usar Python (MicroPython en el ESP32-C3).
