# Détourage d'une photo de création (fond supprimé, PNG transparent).
# Usage : python outils/detourer.py <photo.jpg> <sortie.png>
# Installation (une fois, dans un environnement virtuel) : pip install "rembg[cpu]"
# Modèle : birefnet-general (le plus fin sur les franges, plumes et dentelles ; ~1 Go,
# téléchargé au premier lancement dans ~/.rembg). Prévoir ~14 Go de mémoire : traiter
# les photos une par une, jamais en parallèle.
import sys
from rembg import remove, new_session
from PIL import Image

src, dst = sys.argv[1], sys.argv[2]
session = new_session("birefnet-general")
out = remove(Image.open(src).convert("RGB"), session=session)
out.save(dst)

# Contrôle visuel : la création sur fond magenta, pour repérer les restes de décor.
check = Image.new("RGB", out.size, (255, 0, 255))
check.paste(out, mask=out.split()[3])
check.save(dst.rsplit(".", 1)[0] + "_controle.jpg")
