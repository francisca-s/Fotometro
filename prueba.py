from machine import ADC, I2C, Pin
import sh1106, time

adc = ADC(Pin(3), atten=ADC.ATTN_11DB)
d = None
for n in range(20):
    v = adc.read_uv() / 1000000
    estado = 'SENSOR OK' if v >= 0.15 else 'SIN SENAL'
    try:
        if d is None:
            d = sh1106.SH1106_I2C(128, 64, I2C(0, sda=Pin(8), scl=Pin(9), freq=20000), addr=0x3c)
        d.fill(0)
        d.text('V = %.3f V' % v, 8, 16)
        d.text(estado, 8, 36)
        d.show(True)
        pantalla = 'pantalla OK'
    except OSError:
        d = None
        pantalla = 'SIN PANTALLA'
    print(n, round(v, 3), 'V |', estado, '|', pantalla)
    time.sleep(1)
