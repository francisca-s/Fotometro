from machine import I2C, Pin
import sh1106, turbidity

EJEMPLOS = {'0': 0, '1': 3, '2': 12, '3': 35, '4': 60, '5': 80}

while True:
    t = input('Ejemplo 0-5 (q sale): ').strip()
    if t == 'q':
        break
    if t not in EJEMPLOS:
        continue
    idx = EJEMPLOS[t]
    cat = turbidity.categorize(idx)
    print('VALOR TEORICO, NO MEDIDO:', idx, '%', cat)
    try:
        d = sh1106.SH1106_I2C(128, 64, I2C(0, sda=Pin(8), scl=Pin(9), freq=20000), addr=0x3c)
        d.fill(0)
        d.text('VALOR TEORICO', 12, 0)
        d.text('Indice: %d %%' % idx, 0, 18)
        d.text('Categoria:', 0, 30)
        d.text(cat, 0, 42)
        d.text('NO MEDIDO', 28, 56)
        d.show(True)
    except OSError:
        print('Pantalla sin contacto, repite')
