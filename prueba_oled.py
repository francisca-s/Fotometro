from machine import I2C, Pin
import sh1106, time

for n in range(30):
    try:
        i2c = I2C(0, sda=Pin(5), scl=Pin(6), freq=50000)
        d = sh1106.SH1106_I2C(128, 64, i2c, addr=0x3c)
        d.fill(0)
        d.text('Hola Grupo 1', 0, 0)
        d.show()
        print('OK')
        break
    except OSError as e:
        print('intento', n, e)
        time.sleep(1)
