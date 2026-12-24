import os
import shutil

# The Cushion Did It: the retriever sits at attention in the middle of
# the fluff explosion, wearing one tuft as a wig and one on his nose,
# with the calm dignity of a dog who has never met a cushion. The
# program delivers the finished 1024x1024 picture to the output path.

here = os.path.dirname(os.path.abspath(__file__))
os.makedirs("/output", exist_ok=True)
shutil.copyfile(os.path.join(here, "entry.png"), "/output/entry.png")
