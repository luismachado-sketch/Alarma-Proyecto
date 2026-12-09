# Genera los diagramas UML (clases y casos de uso) del sistema Patitas Felices
from PIL import Image, ImageDraw, ImageFont

ARIAL = r"C:\Windows\Fonts\arial.ttf"
ARIALB = r"C:\Windows\Fonts\arialbd.ttf"

def F(size, bold=False):
    return ImageFont.truetype(ARIALB if bold else ARIAL, size)

HDR = (31, 78, 121)      # azul cabecera
BODY = (255, 255, 255)
BORDER = (60, 60, 60)
TEXT = (20, 20, 20)
ACTOR = (60, 60, 60)


def box(d, x, y, w, h, title, lines, title_h=34, fs=17, title_fs=19):
    d.rectangle([x, y, x + w, y + h], fill=BODY, outline=BORDER, width=2)
    d.rectangle([x, y, x + w, y + title_h], fill=HDR, outline=BORDER, width=2)
    ft = F(title_fs, True)
    tw = d.textlength(title, font=ft)
    d.text((x + (w - tw) / 2, y + (title_h - title_fs) / 2 - 2), title, font=ft, fill=(255, 255, 255))
    fl = F(fs)
    yy = y + title_h + 8
    for ln in lines:
        d.text((x + 12, yy), ln, font=fl, fill=TEXT)
        yy += fs + 6
    return (x, y, x + w, y + h)


def rel(d, p1, p2, label=None, dash=False):
    if dash:
        # dashed line
        import math
        x1, y1 = p1
        x2, y2 = p2
        dist = math.hypot(x2 - x1, y2 - y1)
        if dist == 0:
            return
        n = int(dist / 12)
        for i in range(n):
            if i % 2 == 0:
                a = i / n
                b = (i + 1) / n
                d.line([x1 + (x2 - x1) * a, y1 + (y2 - y1) * a,
                        x1 + (x2 - x1) * b, y1 + (y2 - y1) * b], fill=BORDER, width=2)
    else:
        d.line([p1, p2], fill=BORDER, width=2)
    if label:
        fl = F(15)
        mx = (p1[0] + p2[0]) / 2
        my = (p1[1] + p2[1]) / 2
        tw = d.textlength(label, font=fl)
        d.rectangle([mx - tw / 2 - 5, my - 10, mx + tw / 2 + 5, my + 10], fill=(255, 255, 255))
        d.text((mx - tw / 2, my - 8), label, font=fl, fill=TEXT)


# ---------------------------------------------------------------- clases
W, H = 1700, 1150
img = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(img)

ftitle = F(30, True)
t = "Diagrama de clases - Simulador Patitas Felices"
d.text(((W - d.textlength(t, font=ftitle)) / 2, 18), t, font=ftitle, fill=TEXT)

c1 = box(d, 60, 90, 380, 250, "Usuario", [
    "- id: uuid", "- correo: text", "- contrasena: text (hash)",
    "- nombre: text", "- rol: enum", "- activo: bool", "- creado_en: timestamp"])
c2 = box(d, 60, 470, 380, 210, "Cliente", [
    "- id: uuid", "- usuario_id: uuid (FK)", "- rut: text",
    "- telefono: text", "- direccion: text"])
c3 = box(d, 620, 90, 400, 300, "Mascota", [
    "- id: uuid", "- cliente_id: uuid (FK)", "- nombre: text",
    "- especie: text", "- raza: text", "- edad: int", "- peso: numeric",
    "- alergias: text", "- ficha_clinica: text"])
c4 = box(d, 620, 520, 400, 250, "Cita", [
    "- id: uuid", "- mascota_id: uuid (FK)", "- veterinario_id: uuid (FK)",
    "- fecha_hora: timestamptz", "- motivo: text",
    "- estado: enum (agendada|confirmada|atendida|cancelada)"])
c5 = box(d, 620, 900, 400, 220, "Atencion", [
    "- id: uuid", "- cita_id: uuid (FK)", "- diagnostico: text",
    "- tratamiento: text", "- receta: text", "- proximo_control: date"])
c6 = box(d, 1220, 90, 400, 250, "Producto", [
    "- id: uuid", "- nombre: text", "- categoria: text",
    "- stock: int", "- stock_minimo: int", "- precio: numeric",
    "- vencimiento: date"])
c7 = box(d, 1220, 560, 400, 250, "Venta", [
    "- id: uuid", "- atencion_id: uuid (FK)", "- producto_id: uuid (FK)",
    "- cantidad: int", "- total: numeric", "- medio_pago: enum",
    "- fecha: timestamp"])

# relaciones (centro de bordes)
def center(b):
    return ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)

rel(d, ((c1[0] + c1[2]) / 2, c1[3]), ((c2[0] + c2[2]) / 2, c2[1]), "1 .. 1")
d.text(((c1[0] + c1[2]) / 2 + 12, c1[3] + 8), "tiene perfil", font=F(15), fill=TEXT)

rel(d, (c2[2], center(c2)[1]), (c3[0], center(c3)[1] + 40), "1 .. *")
d.text((c2[2] + 12, center(c2)[1] - 40), "posee", font=F(15), fill=TEXT)

rel(d, (c3[0] + 120, c3[3]), (c4[0] + 120, c4[1]), "1 .. *")
d.text((c3[0] + 130, c3[3] + 12), "agenda", font=F(15), fill=TEXT)

rel(d, (c4[0] + 200, c4[3]), (c5[0] + 200, c5[1]), "1 .. 1")
d.text((c4[0] + 210, c4[3] + 12), "genera", font=F(15), fill=TEXT)

rel(d, (c5[2], center(c5)[1] - 40), (c7[0], center(c7)[1] + 60), "1 .. *")
d.text((c5[2] + 12, center(c5)[1] - 80), "factura", font=F(15), fill=TEXT)

rel(d, (c6[0] + 200, c6[3]), (c7[0] + 200, c7[1]), "1 .. *")
d.text((c6[0] + 210, c6[3] + 12), "incluye", font=F(15), fill=TEXT)

# relacion de dependencia usuario-cliente-mascota ya cubierta; agregar herencia de rol
d.text((60, 1080), "Roles: administrador | veterinario | recepcionista | cliente   (control de acceso por rol + RLS en PostgreSQL)",
       font=F(17, True), fill=(31, 78, 121))

img.save(r"C:\Users\Luis\AppData\Local\Temp\uml_clases.png")

# ---------------------------------------------------------------- casos de uso
W, H = 1700, 1150
img = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(img)
d.text(((W - d.textlength(t, font=ftitle)) / 2, 18),
       "Diagrama de casos de uso - Simulador Patitas Felices", font=ftitle, fill=TEXT)

# sistema
sx0, sy0, sx1, sy1 = 470, 80, 1660, 1090
d.rectangle([sx0, sy0, sx1, sy1], fill=(250, 251, 253), outline=BORDER, width=3)
lbl = "Sistema Patitas Felices"
d.rectangle([(sx0 + sx1) / 2 - 190, sy0 - 22, (sx0 + sx1) / 2 + 190, sy0 + 22],
            fill=(31, 78, 121), outline=BORDER, width=2)
d.text(((sx0 + sx1) / 2 - d.textlength(lbl, font=F(20, True)) / 2, sy0 - 17),
       lbl, font=F(20, True), fill=(255, 255, 255))

use_cases = [
    "Iniciar y cerrar sesion",
    "Registrar cliente y mascota",
    "Agendar y confirmar cita",
    "Registrar atencion veterinaria",
    "Gestionar inventario y farmacia",
    "Emitir venta y boleta",
    "Ver reportes de gestion",
    "Consultar mis mascotas y citas",
    "Administrar usuarios y roles",
]

# actors
actors = [("Administrador", 340, 200), ("Veterinario", 340, 450),
          ("Recepcionista", 340, 700), ("Cliente", 340, 950)]

def actor(d, x, y, name):
    r = 26
    d.ellipse([x - r, y - r, x + r, y + r], outline=ACTOR, width=3)
    d.line([x, y + r, x, y + r + 55], fill=ACTOR, width=3)
    d.line([x - 32, y + r + 18, x + 32, y + r + 18], fill=ACTOR, width=3)
    d.line([x, y + r + 55, x - 26, y + r + 95], fill=ACTOR, width=3)
    d.line([x, y + r + 55, x + 26, y + r + 95], fill=ACTOR, width=3)
    f = F(19, True)
    d.text((x - d.textlength(name, font=f) / 2, y + r + 105), name, font=f, fill=TEXT)

# use case positions
uc_pos = []
y = 130
for i, uc in enumerate(use_cases):
    cx = 900 if i % 2 == 0 else 1330
    uc_pos.append((cx, y))
    y += 118 if i % 2 == 1 else 0
# simple two-column layout
uc_pos = []
col_x = [900, 1330]
for i, uc in enumerate(use_cases):
    col = 0 if i < 5 else 1
    row = i if i < 5 else i - 5
    uc_pos.append((col_x[col], 170 + row * 200))

for (cx, cy), uc in zip(uc_pos, use_cases):
    w = 380
    d.rounded_rectangle([cx - w / 2, cy - 36, cx + w / 2, cy + 36], radius=36,
                        fill=(255, 255, 255), outline=BORDER, width=2)
    f = F(17)
    lines = [uc]
    # wrap
    if d.textlength(uc, font=f) > w - 30:
        words = uc.split()
        half = len(words) // 2
        lines = [" ".join(words[:half]), " ".join(words[half:])]
    ty = cy - (len(lines) * 22) / 2 + 2
    for ln in lines:
        d.text((cx - d.textlength(ln, font=f) / 2, ty), ln, font=f, fill=TEXT)
        ty += 22

# actor -> use case links
mapping = {
    "Administrador": [0, 2, 3, 4, 5, 6, 8],
    "Veterinario": [0, 1, 2, 3, 6],
    "Recepcionista": [0, 1, 2, 4, 5, 6],
    "Cliente": [0, 1, 7],
}
for name, x, y in actors:
    actor(d, x, y, name)
    for idx in mapping[name]:
        cx, cy = uc_pos[idx]
        d.line([x + 34, y + 40, cx - 190, cy], fill=(140, 140, 140), width=1)

img.save(r"C:\Users\Luis\AppData\Local\Temp\uml_casos_uso.png")
print("ok")
