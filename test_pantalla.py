from machine import I2C, Pin
import sh1106, time

for n in range(60):
    try:
        i2c = I2C(0, sda=Pin(8), scl=Pin(9), freq=20000)
        encontrados = i2c.scan()
        if encontrados == [60]:
            d = sh1106.SH1106_I2C(128, 64, i2c, addr=0x3c)
            d.fill(0)
            d.text('PANTALLA OK', 20, 28)
            d.show(True)
            print(n, 'BIEN: pantalla conectada')
        elif not encontrados:
            print(n, 'SIN CONEXION')
        else:
            print(n, 'INESTABLE:', len(encontrados), 'respuestas raras')
    except OSError as e:
        print(n, 'FALLA AL ESCRIBIR', e)
    time.sleep(1)
