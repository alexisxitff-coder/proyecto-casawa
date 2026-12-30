# Builds the dark and tinted Home Screen icons (iOS 18+, issue #47) from
# icons/AppIcon1024.png. The artwork is a night scene, so the dark appearance
# shows it unchanged; the tinted variant is its grayscale (iOS colors it by
# brightness). Run: python3 icons/src/make_appearance_icons.py (needs Pillow).
import os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ICONS = os.path.dirname(HERE)

src = Image.open(os.path.join(ICONS, "AppIcon1024.png")).convert("RGB")
src.save(os.path.join(ICONS, "AppIcon1024-dark.png"))
src.convert("L").save(os.path.join(ICONS, "AppIcon1024-tinted.png"))
