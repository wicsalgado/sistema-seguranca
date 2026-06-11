#include <LiquidCrystal.h>
#include <DHT.h>

#define DHTPIN 6
#define DHTTYPE DHT11

LiquidCrystal lcd(12, 11, 5, 4, 3, 2);
DHT dht(DHTPIN, DHTTYPE);

int pir = 7;
int buzzer = 9;
int ledBranco = 10;
int ledVermelho = 8;
int ldr = A0;

bool sistemaArmado = false;
bool alarmeAtivo = false;

void setup() {

  pinMode(pir, INPUT);

  pinMode(buzzer, OUTPUT);
  pinMode(ledBranco, OUTPUT);
  pinMode(ledVermelho, OUTPUT);

  Serial.begin(9600);

  dht.begin();

  lcd.begin(16, 2);

  lcd.clear();
  lcd.print("Iniciando...");
  delay(2000);
}

void loop() {

  if (Serial.available()) {

    String comando = Serial.readStringUntil('\n');
    comando.trim();

    if (comando == "ARMAR") {

      sistemaArmado = true;

      lcd.clear();
      lcd.setCursor(0, 0);
      lcd.print("SISTEMA");
      lcd.setCursor(0, 1);
      lcd.print("ARMADO");

      delay(1500);
    }

    if (comando == "DESARMAR") {

      sistemaArmado = false;
      alarmeAtivo = false;

      noTone(buzzer);
      digitalWrite(ledVermelho, LOW);

      lcd.clear();
      lcd.setCursor(0, 0);
      lcd.print("SISTEMA");
      lcd.setCursor(0, 1);
      lcd.print("DESARMADO");

      delay(1500);
    }

    if (comando == "ALARME") {

      alarmeAtivo = true;
    }
  }

  float temperatura = dht.readTemperature();

  int valorLDR = analogRead(ldr);

  int movimento = digitalRead(pir);


  if (valorLDR < 500) {
    digitalWrite(ledBranco, HIGH);
  } else {
    digitalWrite(ledBranco, LOW);
  }


  if (alarmeAtivo) {

    digitalWrite(ledVermelho, HIGH);
    tone(buzzer, 1000);

    lcd.clear();
    lcd.setCursor(0, 0);
    lcd.print("!!! ALERTA !!!");

    lcd.setCursor(0, 1);
    lcd.print("INTRUSAO");

  } else {

    noTone(buzzer);
    digitalWrite(ledVermelho, LOW);

    lcd.clear();

    if (sistemaArmado) {

      lcd.setCursor(0, 0);
      lcd.print("Sistema ARMADO");

    } else {

      lcd.setCursor(0, 0);
      lcd.print("Sistema OFF");
    }

    lcd.setCursor(0, 1);
    lcd.print("Temp:");
    lcd.print(temperatura);
    lcd.print("C");
  }


  Serial.print("TEMP=");
  Serial.print(temperatura);

  Serial.print(";LDR=");
  Serial.print(valorLDR);

  Serial.print(";MOV=");
  Serial.println(movimento);

  delay(1000);
}