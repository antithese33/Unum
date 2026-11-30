#!/usr/bin/env python3
# Unum v0.2

import argparse
import time
from pathlib import Path
import pygame

parser = argparse.ArgumentParser(
    description="Unum - Rosary recitation"
)

parser.add_argument(
    "-decade", "-1",
    dest="decade",
    action="store_true",
    help="Decade Rosary (10 Beads)."
)

parser.add_argument(
    "-dom", "-dominican",
    dest="dominican",
    action="store_true",
    help="Dominican rosary (15-Decade) - (Joyful, Sorrowful, Glorious Mysteries)"
)

parser.add_argument(
    "-twenty", "-20",
    dest="twenty",
    action="store_true",
    help="Expanded devotion (20-Decade) - Includes Luminous Mysteries"
)

parser.add_argument(
    "-fatima", "-fatimae",
    dest="fatimae",
    action="store_true",
    help="Include the Oratio Fatimae"
)

parser.add_argument(
    "-q", "-quiet",
    dest="quiet",
    action="store_true",
    help="No audio, text only"
)

args = parser.parse_args()

pygame.mixer.init()

BASE_DIR = Path(__file__).parent
SFX_DIR = BASE_DIR / "sfx/prayer"

def play(file):
    path = SFX_DIR / file
    if not path.exists():
        print(f"Missing audio file: {file}")
        return

    if args.quiet:
        sound = pygame.mixer.Sound(str(path))
        time.sleep(sound.get_length())
    else:
        pygame.mixer.music.load(str(path))
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            time.sleep(0.1)

JOYFUL = [
    "Annunciation of Gabriel to Mary",
    "Visitation of Mary to Saint Elizabeth",
    "Nativity of Jesus at Bethlehem",
    "Presentation of Jesus at the Temple",
    "Finding of the Child Jesus in the Temple",
]

SORROWFUL = [
    "Jesus' Agony in the Garden of Gethsemane",
    "The Scourging at the Pillar",
    "Crowning with Thorns",
    "Jesus Carries His Cross to Calvary",
    "Crucifixion and Death of Jesus",
]

GLORIOUS = [
    "Resurrection of Jesus from the Dead",
    "Ascension of Jesus into Heaven",
    "The Descent of the Holy Spirit",
    "Assumption of Mary into Heaven",
    "Coronation of Mary as Queen of Heaven and Earth",
]

LUMINOUS = [
    "Baptism of Jesus in the Jordan",
    "Miracle at the Wedding Feast of Cana",
    "Jesus Proclaims the Kingdom of God",
    "The Transfiguration on Mount Tabor",
    "Institution of the Eucharist at the Last Supper",
]

def cross():
    print("\n+ In nomine Patris, et Filii, et Spiritus Sancti. Amen.\n")
    play("cross.wav")

def creed():
    print("\nCredo in Deum Patrem omnipoténtem,\nCreatórem cæli et terræ.\nEt in Iesum Christum,\nFílium eius únicum,\nDóminum nostrum,\nqui concéptus est de Spíritu Sancto,\nnatus ex María Vírgine,\npassus sub Póntio Piláto,\ncrucifíxus,\nmórtuus,\net sepúltus,\ndescéndit ad ínfernos,\ntértia die resurréxit a mórtuis,\nascéndit ad cælos,\nsedet ad déxteram Dei Patris omnipoténtis,\ninde ventúrus est iudicáre vivos et mórtuos.\nCredo in Spíritum Sanctum,\nsanctam Ecclésiam cathólicam,\nsanctórum communiónem,\nremissiónem peccatórum,\ncarnis resurrectiónem,\nvitam ætérnam.\nAmen.\n")
    play("creed.wav")

def pater():
    print("\nPater noster,\nqui es in cælis,\nsanctificétur Nomen Tuum.\nAdvéniat regnum Tuum,\nfiat volúntas Tua,\nsicut in cælo et in terra.\nPanem nostrum quotidiánum da nobis hódie,\net dimítte nobis débita nostra,\nsicut et nos dimíttimus debitóribus nostris,\net ne nos indúcas in tentatiónem,\nsed líbera nos a malo.\nAmen.\n")
    play("pater.wav")

def ave():
    print("\nAve María,\ngrátia plena,\nDóminus tecum;\nBenedícta tu in muliéribus et benedíctus fructus ventris tui, Iesus.\nSancta María, Mater Dei,\nora pro nobis peccatóribus,\nnunc et in hora mortis nostræ.\nAmen.\n")
    play("ave.wav")

def gloria():
    print("\n+ Gloria Patri, et Filio, et Spiritui Sancto,\nsicut erat in principio,\net nunc et semper,\net in saecula saeculorum.\nAmen.\n")
    play("gloria.wav")

def fatimae():    
    print("\nO Iesu,\ndimítte nobis debita nostra,\nlibera nos ab igne inferni,\ndeduc in caelum omnes animas,\npraesertim illas quae maxime indigent,\nmisericordia tua.\n")
    play("fatimae.wav")

def salve():
    print("\nSalve, Regína, Máter misericórdiæ,\nvíta, dulcédo, et spes nóstra, sálve.\nad te clamámus éxules fílii Hévæ,\nad te suspirámus, geméntes et flentes\nin hac lacrimárum válle.\nEia, ergo, Advocáta nóstra, íllos túos\nmisericórdes óculos ad nos convérte;\net Iésum, benedíctum frúctum véntris túi,\nnóbis post hoc exsílium osténde.\nO clémens, O pía, O dúlcis Vírgo María.\n")
    play("salve.wav")

def ave3():
    for _ in range(3):
        ave()

def decade():
    pater()
    for _ in range(10):
        ave()
    gloria()
    if args.fatimae:
        fatimae()

def warmup():
    pater()
    ave3()
    gloria()

def ten():
    warmup()
    decade()


def chaplet_with_mysteries(mysteries, chaplet_name):
    print(f"\n- {chaplet_name} Mysteries -\n")

    for i, mystery_name in enumerate(mysteries, start=1):
        print(f"— Mystery {i}: {mystery_name}")
        decade()

if __name__ == "__main__":

    cross()
    creed()
    warmup()

    if args.dominican:
        print("Dominican Rosary (15-Decade)\n")
        chaplet_with_mysteries(JOYFUL, "Joyful")
        chaplet_with_mysteries(SORROWFUL, "Sorrowful")
        chaplet_with_mysteries(GLORIOUS, "Glorious")
    elif args.twenty:
        print("Expanded Rosary (20-Decade)\n")
        chaplet_with_mysteries(JOYFUL, "Joyful")
        chaplet_with_mysteries(SORROWFUL, "Sorrowful")
        chaplet_with_mysteries(GLORIOUS, "Glorious")
        chaplet_with_mysteries(LUMINOUS, "Luminous")
    elif args.decade:
        print("Decade Rosary\n")
        ten()
    else:
        ten()

    salve()
    cross()