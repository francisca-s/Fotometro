import time

from machine import ADC, I2C, Pin

import config
import sh1106
import turbidity

i2c = None
disp = None

adc = ADC(Pin(config.ADC_PIN))
adc.atten(ADC.ATTN_11DB)


def iniciar_pantalla():
    global i2c, disp
    if disp is not None:
        return True
    try:
        if i2c is None:
            i2c = I2C(
                0,
                scl=Pin(config.I2C_SCL),
                sda=Pin(config.I2C_SDA),
                freq=config.OLED_FREQ,
            )
        pantalla = sh1106.SH1106_I2C(128, 64, i2c, addr=config.OLED_ADDR)
    except OSError as exc:
        print("OLED no disponible, continuo por consola:", exc)
        return False
    disp = pantalla
    return True


def mostrar(lineas):
    global disp
    if not iniciar_pantalla():
        return
    try:
        disp.fill(0)
        for numero, texto in enumerate(lineas):
            disp.text(texto, 0, numero * 12)
        disp.show(True)
    except OSError as exc:
        disp = None
        print("OLED sin conexion, reintentare en la proxima:", exc)


def leer_medicion():
    muestras = []
    for _ in range(config.SAMPLES):
        muestras.append(adc.read_uv())
        time.sleep_ms(config.INTERVAL_MS)
    v_adc = turbidity.mediana(muestras) / 1000000
    return {
        "v_adc": v_adc,
        "v_sensor": turbidity.divisor(v_adc),
        "disp_mv": turbidity.dispersion(muestras) / 1000,
        "estado": turbidity.status_rango(v_adc) or "OK",
    }


def imprimir_medicion(med):
    print("V_adc (V): %.3f" % med["v_adc"])
    print("V_sensor (V): %.3f" % med["v_sensor"])
    print("dispersion (mV): %.1f" % med["disp_mv"])
    print("estado: %s" % med["estado"])


def lineas_medicion(med):
    return [
        "Vadc %.3fV d%.1fmV" % (med["v_adc"], med["disp_mv"]),
        "Vsens %.3fV" % med["v_sensor"],
    ]


def leer_referencia():
    try:
        with open(config.REF_FILE, "r") as archivo:
            texto = archivo.read().strip()
        v_ref = float(texto)
    except (OSError, ValueError):
        return None
    if v_ref <= 0:
        return None
    return v_ref


def guardar_referencia(v_ref):
    try:
        with open(config.REF_FILE, "w") as archivo:
            archivo.write(str(v_ref))
        return True
    except OSError as exc:
        print("No se pudo guardar la referencia:", exc)
        return False


def calibrar():
    med = leer_medicion()
    imprimir_medicion(med)
    if med["estado"] != "OK":
        print("Referencia no guardada:", med["estado"])
        mostrar(lineas_medicion(med) + [med["estado"], "NO SE GUARDO"])
        return
    if guardar_referencia(med["v_adc"]):
        print("Referencia guardada: %.3f V" % med["v_adc"])
        mostrar(lineas_medicion(med) + ["CALIBRADO", "Vref %.3fV" % med["v_adc"]])
    else:
        mostrar(lineas_medicion(med) + ["ERROR ARCHIVO", "NO SE GUARDO"])


def medir():
    med = leer_medicion()
    imprimir_medicion(med)
    idx, mensaje = turbidity.evaluar(med["v_adc"], leer_referencia())
    if idx is None:
        print(mensaje)
        mostrar(lineas_medicion(med) + [mensaje, "SIN CLASIFICAR"])
        return
    print("indice (%): %.1f" % idx)
    print("categoria: %s" % mensaje)
    mostrar(lineas_medicion(med) + ["Idx %.1f%%" % idx, mensaje])


def crudo():
    med = leer_medicion()
    imprimir_medicion(med)
    mostrar(lineas_medicion(med) + [med["estado"], "CRUDO"])


def ayuda():
    print("c = calibrar (guarda la mediana de V_adc)")
    print("m = medir (indice, categoria y mensajes)")
    print("r = lectura cruda de diagnostico, sin referencia")
    print("h = ayuda; q = salir")


def main():
    print("Fotometro de turbidez relativa")
    ayuda()
    while True:
        try:
            comando = input("> ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("")
            break
        if comando == "c":
            calibrar()
        elif comando == "m":
            medir()
        elif comando == "r":
            crudo()
        elif comando in ("h", "?", "ayuda"):
            ayuda()
        elif comando in ("q", "salir"):
            break
        elif comando:
            print("Comando desconocido: %s" % comando)


main()
