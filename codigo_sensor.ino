// Medidor de turbidez con clasificacion
// Sensor en A0, linterna del celular como fuente de luz.
// Monitor Serie: 9600 baudios.

const int PIN_SENSOR = A0;
const int N = 50;               // lecturas que se promedian por medicion
const float OSCURO = 10.0;      // lectura con luz bloqueada (la que te daba ~10)

float referencia = 0;           // lectura del agua limpia (100% de luz)

// Espera a que escribas algo y presiones Enter. Devuelve el primer caracter.
char esperarComando() {
  while (Serial.available()) Serial.read();
  while (!Serial.available()) {}
  char c = Serial.read();
  delay(50);
  while (Serial.available()) Serial.read();
  return c;
}

float medir() {
  long suma = 0;
  for (int i = 0; i < N; i++) {
    suma += analogRead(PIN_SENSOR);
    delay(20);
  }
  return suma / (float)N;
}

void calibrar() {
  Serial.println();
  Serial.println("=== CALIBRACION ===");
  Serial.println("Coloca el tubo con AGUA LIMPIA, con la linterna fija en su posicion.");
  Serial.println("Presiona Enter para medir...");
  esperarComando();
  Serial.println("Midiendo...");
  referencia = medir();
  Serial.print("Referencia (agua limpia): ");
  Serial.println(referencia, 1);
  if (referencia > 1000) {
    Serial.println("AVISO: senal casi saturada. Aleja la linterna o atenuala con papel y recalibra con 'r'.");
  } else if (referencia < 100) {
    Serial.println("AVISO: senal muy baja. Acerca la linterna al receptor y recalibra con 'r'.");
  }
}

String clasificar(float pct) {
  if (pct >= 85) return "AGUA CLARA";
  if (pct >= 60) return "LIGERAMENTE TURBIA";
  if (pct >= 35) return "SEMI TURBIA";
  if (pct >= 10) return "TURBIA";
  return "MUY TURBIA / OPACA";
}

void setup() {
  Serial.begin(9600);
  Serial.println("Medidor de turbidez");
  Serial.println("Configura el Monitor Serie en 'Nueva linea' y 9600 baudios.");
  calibrar();
}

void loop() {
  Serial.println();
  Serial.println("Coloca la siguiente MUESTRA en la misma posicion.");
  Serial.println("Presiona Enter para analizar (o escribe 'r' + Enter para recalibrar)...");
  char c = esperarComando();
  if (c == 'r' || c == 'R') {
    calibrar();
    return;
  }

  Serial.println("Analizando...");
  float prom = medir();
  float pct = (prom - OSCURO) / (referencia - OSCURO) * 100.0;
  if (pct < 0) pct = 0;
  if (pct > 100) pct = 100;

  Serial.print("Lectura: ");
  Serial.print(prom, 1);
  Serial.print("   Transmision de luz: ");
  Serial.print(pct, 0);
  Serial.println("%");
  Serial.print("Resultado: ");
  Serial.println(clasificar(pct));
}