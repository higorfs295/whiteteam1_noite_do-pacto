"""
pixel.py — biblioteca mínima de desenho em pixel art.

Ideia: cada parte do corpo (elipse, polígono, linha) vira uma máscara de pixels.
A biblioteca clareia a borda de cima/esquerda, escurece a de baixo/direita e, no
fim, contorna a figura inteira com um pixel escuro. Assim todos os sprites saem
com a mesma luz e o mesmo acabamento, sem retoque manual.

Só depende de Pillow.
"""
from PIL import Image, ImageDraw, ImageChops

CONTORNO = (14, 16, 24)


def rgb(c):
    """Aceita '#rrggbb' ou tupla."""
    if isinstance(c, str):
        c = c.lstrip("#")
        return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))
    return tuple(c[:3])


def tom(c, k):
    """k > 0 clareia (puxando pro amarelo), k < 0 escurece (puxando pro azul)."""
    r, g, b = rgb(c)
    if k >= 0:
        return (int(r + (255 - r) * k), int(g + (248 - g) * k), int(b + (225 - b) * k * .8))
    k = -k
    return (int(r * (1 - k)), int(g * (1 - k)), int(b * (1 - k * .75)))


def _desloca(m, dx, dy):
    r = Image.new("L", m.size, 0)
    r.paste(m, (dx, dy))
    return r


class Sprite:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        self.brilho = []          # pixels que acendem: ficam por cima do contorno

    # ---- partes sombreadas -------------------------------------------------
    def _parte(self, desenha, cor, sombra=True, alfa=255):
        m = Image.new("L", (self.w, self.h), 0)
        desenha(ImageDraw.Draw(m))
        self._cola(m, rgb(cor), alfa)
        if sombra:
            luz = ImageChops.subtract(m, _desloca(m, 1, 1))
            esc = ImageChops.subtract(m, _desloca(m, -1, -1))
            esc2 = ImageChops.subtract(m, _desloca(m, -2, -2))
            self._cola(esc2, tom(cor, -.18), alfa)
            self._cola(luz, tom(cor, .28), alfa)
            self._cola(esc, tom(cor, -.38), alfa)
        return self

    def _cola(self, m, cor, alfa=255):
        chapa = Image.new("RGBA", (self.w, self.h), cor + (alfa,))
        self.img.paste(chapa, (0, 0), m)

    def el(self, x0, y0, x1, y1, cor, sombra=True, alfa=255):
        return self._parte(lambda d: d.ellipse((x0, y0, x1, y1), fill=255), cor, sombra, alfa)

    def ret(self, x0, y0, x1, y1, cor, sombra=True, alfa=255):
        return self._parte(lambda d: d.rectangle((x0, y0, x1, y1), fill=255), cor, sombra, alfa)

    def pol(self, pts, cor, sombra=True, alfa=255):
        return self._parte(lambda d: d.polygon([tuple(p) for p in pts], fill=255), cor, sombra, alfa)

    def lin(self, pts, cor, esp=1, sombra=False):
        return self._parte(lambda d: d.line([tuple(p) for p in pts], fill=255, width=esp), cor, sombra)

    # ---- detalhes ----------------------------------------------------------
    def px(self, cor, *pts):
        for x, y in pts:
            if 0 <= x < self.w and 0 <= y < self.h:
                self.img.putpixel((int(x), int(y)), rgb(cor) + (255,))
        return self

    def fura(self, x0, y0, x1, y1):
        """Abre um buraco transparente (elipse), pra anel, chave e pinça."""
        m = Image.new("L", (self.w, self.h), 0)
        ImageDraw.Draw(m).ellipse((x0, y0, x1, y1), fill=255)
        self.img.putalpha(ImageChops.subtract(self.img.getchannel("A"), m))
        return self

    def luz(self, cor, *pts):
        """Pixel aceso: volta a ser pintado depois do contorno."""
        self.brilho += [(rgb(cor), p) for p in pts]
        return self.px(cor, *pts)

    def olho(self, x, y, cor="#101018", branco="#f4f0e4"):
        """Olho de 2x2 olhando pra direita."""
        return self.px(branco, (x, y), (x, y + 1)).px(cor, (x + 1, y), (x + 1, y + 1))

    # ---- acabamento --------------------------------------------------------
    def fim(self, contorno=CONTORNO):
        a = self.img.getchannel("A").point(lambda v: 255 if v else 0)
        viz = a
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            viz = ImageChops.lighter(viz, _desloca(a, *d))
        borda = ImageChops.subtract(viz, a)
        self._cola(borda, contorno)
        for c, (x, y) in self.brilho:
            if 0 <= x < self.w and 0 <= y < self.h:
                self.img.putpixel((int(x), int(y)), c + (255,))
        return self.img


def tira(quadros):
    """Junta quadros do mesmo tamanho numa folha horizontal."""
    w, h = quadros[0].size
    f = Image.new("RGBA", (w * len(quadros), h), (0, 0, 0, 0))
    for i, q in enumerate(quadros):
        f.paste(q, (i * w, 0))
    return f


def amplia(img, k):
    return img.resize((img.width * k, img.height * k), Image.NEAREST)
