from faker import Faker
import csv

fake = Faker("es_MX")  # español México

def generar(n=10, out="fakers.csv"):
    with open(out, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["nombre", "email", "direccion", "telefono"])
        for _ in range(n):
            writer.writerow([fake.name(), fake.email(), fake.address().replace("\n", " "), fake.phone_number()])
    print("Archivo creado:", out)

if __name__ == "__main__":
    generar(5)