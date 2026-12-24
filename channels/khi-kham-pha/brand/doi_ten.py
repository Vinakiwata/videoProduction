"""Đổi tên kênh sang 'Khỉ Hỏi Vì Sao' (chủ dự án chốt 23/12/2026, tên cũ trùng từ khoá tìm kiếm với kênh khác).
Từ logo và banner gốc (goc/*_cu_*): xoá dòng 'Khám Phá' trên biển gỗ, đặt tấm gỗ mới ngay dưới chữ 'Khỉ'
có chữ 'Hỏi Vì Sao'; dán logo mới vào banner đúng chỗ logo cũ (dò bằng so khớp mẫu) và thay khẩu hiệu.
Font chữ: Baloo 2 ExtraBold (SIL OFL, goc/fonts). Chạy: python3 channels/khi-kham-pha/brand/doi_ten.py"""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
import cv2, numpy as np, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = Path(__file__).resolve().parent
FONT = str(HERE / "goc" / "fonts" / "Baloo2-ExtraBold.ttf")
OUT = HERE / "xuat"

def board(size, scale, seed=3):
    w,h=size; s=4
    im=Image.new("RGBA",(w*s,h*s),(0,0,0,0)); d=ImageDraw.Draw(im)
    r=int(28*scale*s); o=int(7*scale*s)
    d.rounded_rectangle((0,0,w*s-1,h*s-1),r,fill=(74,36,14,255))
    # gradient fill
    inner=Image.new("RGBA",(w*s-2*o,h*s-2*o))
    g=np.zeros((h*s-2*o,w*s-2*o,4),np.uint8)
    t=np.linspace(0,1,h*s-2*o)[:,None]
    top=np.array([214,150,84]); bot=np.array([170,104,48])
    g[...,:3]=(top*(1-t)+bot*t)[:,None,:].astype(np.uint8)[:, :, :] if False else (top*(1-t[...,None])+bot*t[...,None]).astype(np.uint8)
    g[...,3]=255
    inner=Image.fromarray(g)
    mask=Image.new("L",inner.size,0); ImageDraw.Draw(mask).rounded_rectangle((0,0,inner.size[0]-1,inner.size[1]-1),r-o,fill=255)
    im.paste(inner,(o,o),mask)
    d=ImageDraw.Draw(im); R=random.Random(seed)
    for k in range(5):
        y=o+(k+0.7)*(h*s-2*o)/5.4+R.uniform(-5,5)*s
        x0=o+R.uniform(0.02,0.5)*w*s; x1=min(w*s-o,x0+R.uniform(0.15,0.35)*w*s)
        pts=[(x0+(x1-x0)*i/12, y+3*s*np.sin(i*0.9+k)) for i in range(13)]
        d.line(pts,fill=(140,86,40,90),width=int(2.5*scale*s),joint="curve")
    d.rounded_rectangle((o,o,w*s-o,o+int(10*scale*s)),r-o,fill=(240,196,128,120))
    return im.resize((w,h),Image.LANCZOS)
def edit(src, box, top_mid, mid_x, bbox, out, size, stroke, text="Hỏi Vì Sao", scale=1.0):
    im=Image.open(src).convert("RGBA"); a=np.array(im)
    lum=a[...,:3].astype(int).mean(2)
    x0,y0,x1,y1=box; H,W=lum.shape; yy,xx=np.mgrid[0:H,0:W]
    mid=(xx>=mid_x[0])&(xx<=mid_x[1])
    inreg=(xx>=x0)&(xx<=x1)&(yy<=y1)&(yy>=y0)
    m=(inreg&(lum>190)) | (inreg&~(mid&(yy<top_mid))&(lum<85))
    m=cv2.dilate(m.astype(np.uint8)*255,np.ones((5,5),np.uint8)); m[~inreg]=0
    fix=cv2.inpaint(cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2BGR),m,int(9*scale),cv2.INPAINT_TELEA)
    a[...,:3]=cv2.cvtColor(fix,cv2.COLOR_BGR2RGB); im=Image.fromarray(a)
    bx0,by0,bx1,by1=bbox
    b=board((bx1-bx0,by1-by0),scale)
    sh=Image.new("RGBA",im.size,(0,0,0,0)); sh.paste((40,18,6,150),(bx0+int(4*scale),by0+int(8*scale)),b.split()[3])
    im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(4*scale)))
    im.alpha_composite(b,(bx0,by0))
    F=ImageFont.truetype(FONT,size); d=ImageDraw.Draw(im)
    bb=d.textbbox((0,0),text,font=F,stroke_width=stroke); w,h=bb[2]-bb[0],bb[3]-bb[1]
    cx,cy=(bx0+bx1)/2,(by0+by1)/2
    x=cx-w/2-bb[0]; y=cy-h/2-bb[1]+int(4*scale)
    sh=Image.new("RGBA",im.size,(0,0,0,0)); ImageDraw.Draw(sh).text((x,y+int(6*scale)),text,font=F,fill=(60,25,8,220),stroke_width=stroke,stroke_fill=(60,25,8,220))
    im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(2*scale)))
    ImageDraw.Draw(im).text((x,y),text,font=F,fill=(255,246,222,255),stroke_width=stroke,stroke_fill=(74,36,14,255))
    im.save(out); return im


def banner(logo_new):
    L = Image.open(HERE / "goc" / "logo_khi_kham_pha_cu_1024.png").convert("RGBA")
    Bimg = Image.open(HERE / "goc" / "banner_khi_kham_pha_cu_2560x1440.jpg").convert("RGB")
    gray = cv2.cvtColor(np.array(Bimg), cv2.COLOR_RGB2GRAY); roi = gray[450:1000, 450:1050]
    best = None
    for s in np.arange(0.36, 0.46, 0.004):
        w = int(1024 * s); l = np.array(L.resize((w, w), Image.LANCZOS))
        r = cv2.matchTemplate(roi, cv2.cvtColor(l[..., :3], cv2.COLOR_RGB2GRAY), cv2.TM_CCORR_NORMED, mask=(l[..., 3] > 200).astype(np.uint8))
        _, v, _, loc = cv2.minMaxLoc(r)
        if best is None or v > best[0]:
            best = (v, w, (loc[0] + 450, loc[1] + 450))
    _, w, pos = best
    im = Bimg.convert("RGBA"); im.alpha_composite(logo_new.resize((w, w), Image.LANCZOS), pos)
    a = np.array(im.convert("RGB"))
    x0, y0, x1, y1 = 975, 540, 1700, 760
    reg = a[y0:y1, x0:x1].astype(int)
    m = ~((reg[..., 2] > reg[..., 0] + 45) & (reg[..., 2] > 150))
    m = cv2.dilate(m.astype(np.uint8) * 255, np.ones((7, 7), np.uint8))
    full = np.zeros(a.shape[:2], np.uint8); full[y0:y1, x0:x1] = m
    fix = cv2.inpaint(cv2.cvtColor(a, cv2.COLOR_RGB2BGR), full, 15, cv2.INPAINT_TELEA)
    im = Image.fromarray(cv2.cvtColor(fix, cv2.COLOR_BGR2RGB)).convert("RGBA")
    for t, cy, size, fill in (("Thắc mắc mọi điều", 598, 84, (255, 255, 255, 255)), ("Hỏi vì sao mỗi ngày", 702, 78, (255, 201, 7, 255))):
        f = ImageFont.truetype(FONT, size); d = ImageDraw.Draw(im); st = 8
        bb = d.textbbox((0, 0), t, font=f, stroke_width=st); tw, th = bb[2] - bb[0], bb[3] - bb[1]
        x = 1335 - tw / 2 - bb[0]; y = cy - th / 2 - bb[1]
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((x + 3, y + 6), t, font=f, fill=(60, 25, 8, 170), stroke_width=st, stroke_fill=(60, 25, 8, 170))
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(3)))
        ImageDraw.Draw(im).text((x, y), t, font=f, fill=fill, stroke_width=st, stroke_fill=(74, 36, 14, 255))
    return im.convert("RGB")


if __name__ == "__main__":
    logo = edit(str(HERE / "goc" / "logo_khi_kham_pha_cu_1024.png"), (168, 712, 890, 872), 735, (330, 705), (150, 737, 895, 880),
                str(OUT / "logo_khi_hoi_vi_sao_1024.png"), 130, 10)
    logo.save(HERE / "mascot" / "logo.png")
    for n, s in (("avatar_youtube_800.png", 800), ("avatar_tiktok_800.png", 800), ("avatar_tiktok_200.png", 200)):
        bg = Image.new("RGBA", (1024, 1024), (255, 255, 255, 255)); bg.alpha_composite(logo)
        bg.convert("RGB").resize((s, s), Image.LANCZOS).save(OUT / n)
    banner(logo).save(OUT / "anh_bia_youtube_2560x1440.jpg", quality=93)
    print("Đã xuất logo, avatar, ảnh bìa 'Khỉ Hỏi Vì Sao' vào", OUT)
