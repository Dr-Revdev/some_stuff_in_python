from pathlib import Path

dossier = Path("test_files")

dossier.mkdir(parents=True, exist_ok=True)

for i in range(1, 100):
    nom = f"nom_pas_important__{i:03}.txt"
    (dossier / nom).write_text("patate\n", encoding="utf-8")

print("OK")

for p in Path("test_files").iterdir():
    print(p.name)