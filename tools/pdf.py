# 用法: python3 tools/pdf.py <截圖資料夾> <輸出.pdf>
import sys, glob
from PIL import Image
d, out = sys.argv[1], sys.argv[2]
ims = [Image.open(f).convert('RGB') for f in sorted(glob.glob(d + '/s*.jpg'))]
ims[0].save(out, save_all=True, append_images=ims[1:], resolution=150, quality=70)
print(out, len(ims))
