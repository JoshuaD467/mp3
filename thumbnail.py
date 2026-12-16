import os
from PIL import Image

size = (500,500)
images = ["artworks-J9QYLEzyGQZW2ZmW-kRG4KQ-t500x500.jpg"]

for infile in images:
    outfile = os.path.splitext(infile)[0] + "_thumb.jpg"
    try:
        with Image.open(infile) as im:
            im.thumbnail(size)
            im.save(outfile, "JPEG")
            im.show()  
    except OSError:
        print("cannot create thumbnail for", infile)