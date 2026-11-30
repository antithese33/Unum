#!/usr/bin/env python3
# Unum v0.1

import argparse
import time
from pathlib import Path
import pygame

parser = argparse.ArgumentParser(
    description="Rosary recitation"
)

parser.add_argument(
    "-20",
    action="store_true",
    help="Expanded devotion (20-Decade) - (Saint John Paul II)"
)

parser.add_argument(
    "-dominican",
    action="store_true",
    help="Dominican rosary (15-Decade) - (Joyful, Sorrowful, Glorious only)"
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

    pygame.mixer.music.load(str(path))
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        time.sleep(0.1)

def cross():
    print("\n+ In nomine Patris, et Filii, et Spiritus Sancti. Amen.\n")
    play("cross.wav")

def creed():
    print("\nCredo in Deum Patrem omnipotentem,\nCreatorem caeli et terrae.\nEt in Iesum Christum,\nFílium eius unicum,\nDominum nostrum,\nqui conceptus est de Spíritu Sancto,\nnatus ex María Vírgine,\npassus sub Pontio Pilato,\ncrucifíxus,\nmortuus,\net sepultus,\ndescendit ad ínfernos,\ntertia die resurrexit a mortuis,\nascendit ad caelos,\nsedet ad dexteram Dei Patris omnipotentis,\ninde venturus est iudicare vivos et mortuos.\nCredo in Spíritum Sanctum,\nsanctam Ecclesiam catholicam,\nsanctorum communionem,\nremissionem peccatorum,\ncarnis resurrectionem,\nvitam aeternam.\nAmen.\n")
    play("creed.wav")

def pater():
    print("\nPater noster,\nqui es in caelis,\nsanctificetur Nomen Tuum.\nAdveniat regnum Tuum,\nfiat voluntas Tua,\nsicut in caelo et in terra.\nPanem nostrum quotidianum da nobis hodie,\net dimitte nobis debita nostra,\nsicut et nos dimittimus debitoribus nostris,\net ne nos inducas in tentationem,\nsed libera nos a malo.\nAmen.\n")
    play("pater.wav")

def ave():
    print("\nAve Maria,\ngratia plena,\nDominus tecum;\nBenedicta tu in mulieribus et benedictus fructus ventris tui, Iesus.\nSancta Maria, Mater Dei,\nora pro nobis peccatoribus,\nnunc et in hora mortis nostrae.\nAmen.\n")
    play("ave.wav")

def gloria():
    print("\n+ Gloria Patri, et Filio, et Spiritui Sancto,\nsicut erat in principio,\net nunc et semper,\net in saecula saeculorum.\nAmen.\n")
    play("gloria.wav")

def fatimae():    
    print("\nO Jesu,\ndimítte nobis debita nostra,\nlibera nos ab igne inferni,\ndeduc in caelum omnes animas,\npraesertim illas quae maxime indigent,\nmisericordia tua.\n")
    play("fatimae.wav")

def salve():
    print("\nSalve, Regina, Mater misericordiae,\nvita, dulcedo, et spes nostra, salve.\nad te clamamus exsules filii Hevae,\nad te suspiramus, gementes et flentes\nin hac lacrimarum valle.\nEia, ergo, advocata nostra, illos tuos\nmisericordes oculos ad nos converte;\net Iesum, benedictum fructum ventris tui,\nnobis post hoc exsilium ostende.\nO clemens, O pia, O dulcis Virgo Maria.\n")
    play("salve.wav")

def ave3():
    for _ in range(3):
        ave()

def decade():
    for _ in range(10):
        ave()

JOYFUL = [
    "1 - Annunciation of Gabriel to Mary",
    "2 - Visitation of Mary to St. Elizabeth",
    "3 - Nativity of Jesus at Bethlehem",
    "4 - Presentation of Jesus at the Temple",
    "5 - Finding of the Child Jesus in the Temple",
]

SORROWFUL = [
    "1 - Jesus' Agony in the Garden of Gethsemane",
    "2 - The Scourging at the Pillar",
    "3 - Crowning with Thorns",
    "4 - Jesus Carries His Cross to Calvary",
    "5 - Crucifixion and Death of Jesus",
]

GLORIOUS = [
    "1 - Resurrection of Jesus from the Dead",
    "2 - Ascension of Jesus into Heaven",
    "3 - The Descent of the Holy Spirit",
    "4 - Assumption of Mary into Heaven",
    "5 - Coronation of Mary as Queen of Heaven and Earth",
]

LUMINOUS = [
    "1 - Baptism of Jesus in the Jordan",
    "2 - Miracle at the Wedding Feast of Cana",
    "3 - Jesus Proclaims the Kingdom of God",
    "4 - The Transfiguration on Mount Tabor",
    "5 - Institution of the Eucharist at the Last Supper",
]

def chaplet_with_mysteries(mysteries, chaplet_name):
    print(f"\n- {chaplet_name} Mysteries -\n")

    creed()
    pater()
    ave3()
    gloria()

    for i, mystery_name in enumerate(mysteries, start=1):
        print(f"— Mystery {i}: {mystery_name}")
        pater()
        decade()
        gloria()

if __name__ == "__main__":

    cross()

    if args.dominican:
        if args.dominican:
            print(">>> Dominican Rosary (15-Decade)\n")
            chaplet_with_mysteries(JOYFUL, "Joyful")
            chaplet_with_mysteries(SORROWFUL, "Sorrowful")
            chaplet_with_mysteries(GLORIOUS, "Glorious")
        else:
            print(">>> Expanded Rosary (20-Decade)\n")
            chaplet_with_mysteries(JOYFUL, "Joyful")
            chaplet_with_mysteries(SORROWFUL, "Sorrowful")
            chaplet_with_mysteries(GLORIOUS, "Glorious")
            chaplet_with_mysteries(LUMINOUS, "Luminous")
    else:
        print("- Single Chaplet\n")
        chaplet_with_mysteries(JOYFUL, "Joyful")

    cross()