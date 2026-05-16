import sys
import asyncio
import logging

logging.basicConfig(level=logging.INFO)

async def feldolgoz(szam):
    logging.info(f"Feldolgozás: {szam}")
    await asyncio.sleep(1)
    return szam * 2

async def main():
    logging.info("Program elindult")

    szamok = []

    for adat in sys.argv[1:]:
        try:
            szamok.append(int(adat))
        except ValueError:
            logging.error(f"Nem szám: {adat}")

    eredmenyek = await asyncio.gather(
        *(feldolgoz(szam) for szam in szamok)
    )

    print("Eredmények:", eredmenyek)

asyncio.run(main())