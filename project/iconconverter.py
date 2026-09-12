import os
import sys
from PIL import Image
import glob

images = glob.glob(os.path.join(os.getcwd(), "input/**/*.png"), recursive=True)
print(sorted(os.path.basename(x) for x in images))

# for infile in sys.argv[1:]:
#     f, e = os.path.splitext(infile)
#     outfile = f + ".jpg"
#     if infile != outfile:
#         try:
#             with Image.open(infile) as im:
#                 im.save(outfile)
#         except OSError:
#             print("cannot convert", infile)