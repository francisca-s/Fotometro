from config import (
    CAT_BAJA_MAX,
    CAT_MEDIA_MAX,
    CAT_SIMILAR_REF_MAX,
    R1,
    R2,
    REPEAT_MARGIN,
    V_ADC_MAX,
    V_ADC_MIN,
)


def divisor(v_adc, r1=R1, r2=R2):
    return v_adc * (r1 + r2) / r2


def mediana(samples):
    if not samples:
        raise ValueError("mediana de lista vacía")
    ordered = sorted(samples)
    n = len(ordered)
    mid = n // 2
    if n % 2 == 1:
        return ordered[mid]
    return (ordered[mid - 1] + ordered[mid]) / 2


def dispersion(samples):
    return max(samples) - min(samples)


def index(v_ref, v_muestra):
    if v_ref is None or v_ref == 0:
        return None
    idx = (v_ref - v_muestra) * 100 / v_ref
    return max(0.0, min(100.0, idx))


def categorize(idx):
    if idx is None:
        return "CALIBRAR"
    if idx < CAT_SIMILAR_REF_MAX:
        return "SIMILAR A REF"
    if idx < CAT_BAJA_MAX:
        return "BAJA"
    if idx < CAT_MEDIA_MAX:
        return "MEDIA"
    return "ALTA"


def excede_referencia(v_ref, v_muestra, margen=REPEAT_MARGIN):
    if v_ref is None or v_ref == 0:
        return False
    return v_muestra > v_ref * (1 + margen)


def status_rango(v_adc):
    if v_adc is None:
        return None
    if v_adc > V_ADC_MAX:
        return "FUERA DE RANGO"
    if v_adc < V_ADC_MIN:
        return "REVISAR SENSOR"
    return None


def evaluar(v_adc, v_ref):
    estado = status_rango(v_adc)
    if estado is not None:
        return None, estado
    if v_ref is None or v_ref <= 0:
        return None, "CALIBRAR"
    if excede_referencia(v_ref, v_adc):
        return None, "REPETIR REFERENCIA"
    idx = index(v_ref, v_adc)
    return idx, categorize(idx)
