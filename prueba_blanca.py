from machine import I2C, Pin
import sh1106, time

for n in range(60):
    try:
        i2c = I2C(0, sda=Pin(5), scl=Pin(6), freq=20000)
        d = sh1106.SH1106_I2C(128, 64, i2c, addr=0x3c)
        d.contrast(255)
        d.fill(1)
        d.show()
        print('intento', n, 'OK')
    except OSError as e:
        print('intento', n, 'error', e)
    time.sleep(1)
