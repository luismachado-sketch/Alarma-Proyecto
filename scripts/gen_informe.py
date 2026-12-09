# -*- coding: utf-8 -*-
"""Genera el informe EV-04 'Patitas Felices' en formato DOCX."""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r"C:\Users\Luis\Desktop\Informe_EV04_Patitas_Felices.docx"
IMG_CLASES = r"C:\Users\Luis\AppData\Local\Temp\uml_clases.png"
IMG_USOS = r"C:\Users\Luis\AppData\Local\Temp\uml_casos_uso.png"

AZUL = RGBColor(0x1F, 0x4E, 0x79)

doc = Document()

# ------------------------------------------------------------------ página
sec = doc.sections[0]
sec.page_width = Cm(21.59)      # carta
sec.page_height = Cm(27.94)
sec.top_margin = Cm(2.5)
sec.bottom_margin = Cm(2.5)
sec.left_margin = Cm(3)
sec.right_margin = Cm(3)

# ------------------------------------------------------------------ estilos
normal = doc.styles["Normal"]
normal.font.name = "Times New Roman"
normal.font.size = Pt(12)
normal.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
pf = normal.paragraph_format
pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
pf.space_after = Pt(6)

for name, size in (("Heading 1", 14), ("Heading 2", 13), ("Heading 3", 12)):
    st = doc.styles[name]
    st.font.name = "Times New Roman"
    st.font.size = Pt(size)
    st.font.bold = True
    st.font.color.rgb = RGBColor(0, 0, 0)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    st.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    st.paragraph_format.space_before = Pt(12)
    st.paragraph_format.space_after = Pt(6)
    st.paragraph_format.keep_with_next = True


def H(text, level=1):
    return doc.add_heading(text, level=level)


def P(text, bold=False, italic=False, align=None, size=None, space_after=None):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.bold = bold
    r.italic = italic
    if size:
        r.font.size = Pt(size)
    if align is not None:
        p.alignment = align
    if space_after is not None:
        p.paragraph_format.space_after = Pt(space_after)
    return p


def BUL(text):
    p = doc.add_paragraph(text, style="List Bullet")
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    p.paragraph_format.space_after = Pt(3)
    return p


def shade(cell, color):
    tcPr = cell._tc.get_or_add_tcPr()
    el = OxmlElement("w:shd")
    el.set(qn("w:val"), "clear")
    el.set(qn("w:color"), "auto")
    el.set(qn("w:fill"), color)
    tcPr.append(el)


def TABLA(rows, widths=None, fs=11, caption=None, zebra=True):
    if caption:
        cp = doc.add_paragraph()
        cr = cp.add_run(caption)
        cr.bold = True
        cr.font.size = Pt(11)
        cr.font.name = "Times New Roman"
        cp.alignment = WD_ALIGN_PARAGRAPH.LEFT
        cp.paragraph_format.space_before = Pt(8)
        cp.paragraph_format.space_after = Pt(3)
        cp.paragraph_format.keep_with_next = True
    t = doc.add_table(rows=len(rows), cols=len(rows[0]))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            c = t.cell(i, j)
            c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = c.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            r = p.add_run(str(val))
            r.font.name = "Arial"
            r.font.size = Pt(fs)
            if i == 0:
                r.bold = True
                shade(c, "D9E2F3")
            elif zebra and i % 2 == 0:
                shade(c, "F2F2F2")
            if widths:
                c.width = Cm(widths[j])
    if widths:
        for row in t.rows:
            for j, c in enumerate(row.cells):
                c.width = Cm(widths[j])
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


def FIG(path, width_cm, caption):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(3)
    p.add_run().add_picture(path, width=Cm(width_cm))
    c = doc.add_paragraph()
    c.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = c.add_run(caption)
    r.italic = True
    r.font.size = Pt(11)
    r.font.name = "Times New Roman"
    c.paragraph_format.space_after = Pt(10)


def PLACEHOLDER(texto):
    """Caja de reemplazo para capturas de pantalla."""
    t = doc.add_table(rows=1, cols=1)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = t.cell(0, 0)
    c.width = Cm(15.5)
    shade(c, "FFF2CC")
    p = c.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    r = p.add_run(texto)
    r.bold = True
    r.font.name = "Arial"
    r.font.size = Pt(11)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def NUMPAGINA():
    p = doc.sections[0].footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run()
    f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin")
    it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = "PAGE"
    f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "end")
    r._r.append(f1); r._r.append(it); r._r.append(f2)
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)


# =================================================================== PORTADA
def salto_pagina():
    doc.add_page_break()


t = doc.add_paragraph()
t.alignment = WD_ALIGN_PARAGRAPH.CENTER
t.paragraph_format.space_before = Pt(60)
r = t.add_run("«Patitas Felices»: simulador de gestión de clínica veterinaria con roles de usuario, pruebas de seguridad OWASP y cumplimiento de la normativa chilena de delitos informáticos")
r.bold = True
r.font.size = Pt(20)
r.font.name = "Times New Roman"

t2 = doc.add_paragraph()
t2.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = t2.add_run("Informe de evaluación EV-04")
r.bold = True
r.font.size = Pt(16)

for linea, tam, negrita in [
    ("Asignatura: Ingeniería de Software", 12, False),
    ("Docente: Hans Alarcón", 12, False),
    ("Unidad de Aprendizaje 3: Implementación de prototipos de proyectos de software", 12, False),
    ("Evaluación EV-04: Detección de vulnerabilidades y cumplimiento normativo en aplicaciones web", 12, False),
]:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rr = p.add_run(linea)
    rr.font.size = Pt(tam)
    rr.bold = negrita

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(30)
rr = p.add_run("Integrantes:")
rr.bold = True
rr.font.size = Pt(12)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
rr = p.add_run("Luis Gabriel Machado Vasquez")
rr.font.size = Pt(12)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(30)
rr = p.add_run("9 de diciembre de 2026")
rr.font.size = Pt(12)

salto_pagina()

# =================================================================== ÍNDICE
h = doc.add_heading("Índice de contenidos", level=1)
p = doc.add_paragraph()
run = p.add_run()
f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin")
f1.set(qn("w:dirty"), "true")
it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve")
it.text = 'TOC \\o "1-3" \\h \\z \\u'
f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "separate")
tx = OxmlElement("w:t")
tx.text = "Si el índice aparece vacío, posicionar el cursor y presionar F9 para actualizarlo."
f3 = OxmlElement("w:fldChar"); f3.set(qn("w:fldCharType"), "end")
run._r.append(f1); run._r.append(it); run._r.append(f2); run._r.append(tx); run._r.append(f3)

salto_pagina()

# =============================================================== 1. INTRO
H("1. Introducción", 1)
P("El presente informe documenta el desarrollo del prototipo de software denominado «Patitas Felices», una aplicación web diseñada para simular la gestión integral de una clínica veterinaria: registro de clientes y mascotas, agendamiento de citas, registro de atenciones veterinarias, control de inventario de farmacia y emisión de ventas. El producto responde a los requerimientos de la Unidad de Aprendizaje 3 de la asignatura Ingeniería de Software y contempla buenas prácticas de desarrollo, control de acceso por roles y controles de seguridad verificables.")
P("El sistema se construye sobre el stack tecnológico común definido por la asignatura, compuesto por Visual Studio Code como editor, Claude como asistente de inteligencia artificial, Node.js y npm como entorno de desarrollo, React con JavaScript para el frontend, Vite como herramienta de compilación, Git y GitHub para el control de versiones, Supabase sobre PostgreSQL como backend, autenticación y base de datos, y Vercel como plataforma de alojamiento.")
P("El informe integra el trabajo de prototipación, roles, stack y metodología de la etapa previa con las tres actividades que exige la evaluación EV-04: en la sección 8 se presentan tres pruebas de seguridad basadas en OWASP con su proceso y resultados documentados; en la sección 9 se registra el análisis de vulnerabilidades realizado con OWASP ZAP, clasificando los hallazgos según su severidad; y en la sección 10 se investiga la normativa vigente en Chile sobre delitos informáticos, identificando los delitos tipificados y las sanciones asociadas. Adicionalmente, se incorporan los diagramas UML del sistema (sección 6), las correcciones de código derivadas de las pruebas y de los estándares ISO 27000 (sección 7) y el análisis de confiabilidad, códigos de ética e instrumentos jurídicos que regulan la profesión (sección 11).")

# ====================================================== 2. METODOLOGÍA
H("2. Metodología de desarrollo", 1)
P("Se seleccionó una metodología ágil de tipo Scrum adaptada, por su congruencia con la naturaleza del caso de negocio y con la alternativa de solución escogida. El proyecto se construye de forma iterativa e incremental, lo que permite validar cada incremento con el cliente antes de avanzar a la siguiente funcionalidad.")
P("Las razones de la selección de la metodología fueron:")
BUL("El alcance del prototipo está bien definido y puede dividirse en incrementos cortos.")
BUL("El equipo requiere retroalimentación frecuente para ajustar la interfaz y los permisos de cada rol.")
BUL("El ciclo de vida corto de una aplicación web permite entregar valor en cada iteración.")
BUL("Favorece la incorporación temprana de revisiones de seguridad mediante integración continua.")
P("Las técnicas aplicables asociadas a esta metodología fueron:")
BUL("Historias de usuario para representar los requisitos funcionales desde la perspectiva del usuario final.")
BUL("Backlog de producto priorizado por valor de negocio.")
BUL("Sprints de una semana con revisión al cierre para demostrar el avance.")
BUL("Definición de terminado que incluye revisión de código, pruebas manuales y verificación de seguridad.")
BUL("Tablero de trabajo con las columnas pendiente, en progreso y hecha, reflejadas además en la propia aplicación.")

# ====================================================== 3. ALCANCES
H("3. Alcances y limitaciones de la solución", 1)
H("3.1 Alcances", 2)
BUL("Gestión de clientes y mascotas: registro, consulta, modificación y eliminación.")
BUL("Agendamiento y confirmación de citas con veterinario asignado y control de estados.")
BUL("Registro de atenciones veterinarias con diagnóstico, tratamiento, receta y próximo control.")
BUL("Control de inventario de farmacia con stock mínimo y fechas de vencimiento.")
BUL("Emisión de ventas y boletas asociadas a la atención y a los productos entregados.")
BUL("Autenticación con correo y contraseña mediante Supabase Auth.")
BUL("Cuatro roles de acceso con permisos diferenciados: administrador, veterinario, recepcionista y cliente.")
BUL("Reportes de gestión por citas, ventas y producción veterinaria.")
BUL("Persistencia de datos en PostgreSQL con políticas de seguridad por fila (RLS).")
BUL("Diseño responsivo adaptable a pantallas de escritorio y móviles.")

H("3.2 Limitaciones", 2)
BUL("No contempla facturación electrónica ni emisión de documentos tributarios; las ventas se registran de forma simulada.")
BUL("No incluye notificaciones por correo ni mensajería SMS al cliente.")
BUL("No gestiona historial de versiones de las fichas clínicas.")
BUL("El control de acceso a nivel de fila depende de la configuración de Supabase y debe mantenerse al actualizar el esquema.")
BUL("No se realizaron pruebas automatizadas de rendimiento ni de carga.")
BUL("La exportación de reportes a formato PDF no forma parte de esta versión.")

H("3.3 Aspectos técnicos, operativos y de recursos humanos", 2)
TABLA([
    ["Aspecto", "Descripción"],
    ["Técnicos", "Navegador moderno con soporte de JavaScript y acceso a internet para consultar la API de Supabase; HTTPS obligatorio en todas las rutas."],
    ["Operativos", "Requiere un usuario administrador que asigne roles, un recepcionista que registre clientes y citas, y un veterinario responsable de cada atención para mantener la trazabilidad clínica."],
    ["Recursos humanos", "Desarrollador con conocimientos de React, SQL y control de versiones; tiempo estimado de 6 semanas, con revisiones de seguridad en cada sprint."],
], widths=[3.5, 12.0])

H("3.4 Sistemas críticos del proceso y normativa de delitos informáticos", 2)
P("El criterio de evaluación exige considerar los sistemas críticos del proceso y la normativa de delitos informáticos. El sistema «Patitas Felices» no se clasifica como un sistema crítico en el sentido de la normativa de seguridad de la información, porque no controla operaciones que pongan directamente en riesgo bienes o personas; sin embargo, sí maneja información personal de clientes y antecedentes clínicos de mascotas, por lo que se le aplican controles de seguridad proporcionales al riesgo.")
P("En Chile, la Ley Nº 21.459, publicada en el Diario Oficial el 20 de junio de 2022, modernizó el marco normativo de los delitos informáticos, derogando la Ley Nº 19.223 y adecuando la legislación al Convenio de Budapest sobre Ciberdelincuencia. Dicha ley tipifica conductas como el acceso ilícito a sistemas informáticos, la interceptación ilícita de datos, la falsificación informática y el fraude informático, conductas directamente relacionadas con un sistema que guarda la información de sus usuarios. El prototipo responde a esa normativa exigiendo inicio de sesión antes de cualquier operación, verificando el rol del usuario antes de ejecutar cada consulta, almacenando las contraseñas mediante funciones de hash que impiden recuperarlas en texto plano, cifrando todo el tráfico mediante HTTPS y manteniendo las credenciales en variables de entorno fuera del código fuente. Además, cada atención y cada venta registran a su responsable y sus fechas, lo que deja trazabilidad de las operaciones.")

# ====================================================== 4. STACK
H("4. Prototipo funcional y stack tecnológico", 1)
P("Se desarrolló un prototipo de software funcional utilizando el stack tecnológico indicado por la asignatura. La tabla siguiente presenta cada componente del stack y su función dentro del proyecto.")
TABLA([
    ["Componente", "Tecnología", "Función en el proyecto"],
    ["Editor de código", "Visual Studio Code", "Entorno donde se crea, revisa y ejecuta el código."],
    ["Asistente de IA", "Claude", "Asistencia para generar, explicar y depurar código."],
    ["Entorno de desarrollo", "Node.js + npm", "Ejecuta JavaScript y gestiona las dependencias."],
    ["Frontend", "React + JavaScript", "Construcción de pantallas, formularios y componentes."],
    ["Herramienta de desarrollo", "Vite", "Crea el proyecto, lo prueba localmente y compila para publicación."],
    ["Control de versiones", "Git", "Registra cambios y mantiene el historial del proyecto."],
    ["Repositorio", "GitHub", "Aloja el código y facilita ramas y revisiones."],
    ["Backend y base de datos", "Supabase + PostgreSQL", "Datos relacionales, autenticación y API."],
    ["Alojamiento web", "Vercel", "Publica el frontend y lo actualiza desde GitHub."],
], widths=[4.0, 4.5, 7.0])

H("4.1 Requisitos funcionales y no funcionales cubiertos", 2)
P("Requisitos funcionales cubiertos:", bold=True)
BUL("Registrar un cliente con RUT, teléfono y dirección, y asociar una o varias mascotas.")
BUL("Agendar una cita indicando mascota, veterinario, fecha, hora y motivo, y cambiar su estado.")
BUL("Registrar una atención con diagnóstico, tratamiento, receta y próximo control.")
BUL("Administrar productos con stock, stock mínimo y vencimiento, y registrar ventas asociadas.")
BUL("Consultar reportes de gestión por período, por veterinario y por producto.")
BUL("Iniciar y cerrar sesión, y administrar usuarios y roles desde el panel del administrador.")
P("Requisitos no funcionales cubiertos:", bold=True)
BUL("Usabilidad: navegación consistente con etiquetas claras y retroalimentación inmediata al usuario.")
BUL("Seguridad: contraseñas de al menos ocho caracteres, control de acceso verificado en la interfaz y en la base de datos, y tráfico cifrado mediante HTTPS.")
BUL("Rendimiento: compilación de producción con cargas diferidas por ruta para reducir el tiempo de inicio.")
BUL("Disponibilidad: diseño responsivo que funciona desde 360 px hasta pantallas de escritorio.")
BUL("Mantenibilidad: separación en capas de datos, permisos, contexto y presentación.")

H("4.2 Modelo de entrega como Software as a Service", 2)
P("Se asume que el sistema «Patitas Felices» se ofrecerá como Software as a Service, es decir, como software entregado por suscripción y ejecutado en la nube sin instalación por parte del cliente, dentro del modelo de Cloud Computing. En IaaS el proveedor entrega la infraestructura, en PaaS entrega la plataforma y en SaaS entrega el software terminado, que es la modalidad elegida para este proyecto. Las seis categorías de tecnologías necesarias se resumen a continuación.")
TABLA([
    ["Categoría", "Tecnología", "Motivo de la elección"],
    ["Plataforma de despliegue", "Vercel", "Despliegue continuo desde GitHub, certificados SSL y red global de entrega."],
    ["Base de datos en la nube", "Supabase + PostgreSQL", "API automática, respaldos y restricciones por fila (RLS)."],
    ["Autenticación y control de acceso", "Supabase Auth", "Integración nativa con la base de datos y hash de contraseñas."],
    ["Almacenamiento de archivos", "Supabase Storage", "Permisos unificados con la base de datos para imágenes de mascotas."],
    ["Facturación y suscripciones", "Stripe", "Cumplimiento PCI DSS y modo de prueba para simulación de cobros."],
    ["Monitoreo y seguridad", "Sentry y Vercel Analytics", "Detección temprana de errores y métricas de uso."],
], widths=[4.2, 4.3, 7.0])

# ====================================================== 5. ROLES
H("5. Roles en el prototipo", 1)
P("El prototipo contempla cuatro roles diferenciados. Cada rol recibe accesos, pantallas y restricciones propias, implementadas tanto en la interfaz de usuario como en las políticas de seguridad por fila de la base de datos.")
TABLA([
    ["Rol", "Accesos", "Pantallas", "Restricciones"],
    ["Administrador (dueño)", "CRUD completo sobre clientes, mascotas, citas, productos y ventas; gestión de usuarios y roles; reportes.", "Panel, Usuarios, Reportes, todas las secciones.", "No puede eliminarse a sí mismo ni desactivar el último administrador."],
    ["Veterinario", "Registra atenciones, consulta y agenda citas, revisa fichas clínicas y reportes de producción.", "Citas, Pacientes, Atenciones, Reportes.", "No elimina clientes ni administra usuarios ni precios de productos."],
    ["Recepcionista", "Registra clientes y mascotas, agenda y confirma citas, registra ventas de mostrador.", "Clientes, Mascotas, Citas, Ventas.", "No accede a fichas clínicas completas ni a la gestión de usuarios."],
    ["Cliente (dueño de mascota)", "Consulta sus mascotas, sus citas y sus atenciones.", "Mis mascotas, Mis citas.", "No ve información de otros clientes ni reportes de gestión."],
], widths=[3.0, 5.0, 3.7, 3.8])
P("La verificación se realizó iniciando sesión con una cuenta de cada rol. El cliente visualizó únicamente sus propias mascotas y citas, la barra de navegación ocultó los enlaces de Usuarios y Reportes y, al intentar acceder directamente a la ruta de administración, se mostró un mensaje de acceso restringido. De la misma forma, el recepcionista no encontró la opción de eliminar pacientes en la interfaz y el veterinario no pudo modificar precios de productos.")

# ====================================================== 6. UML
H("6. Modelamiento UML del sistema", 1)
P("Se generaron los diagramas UML apropiados a la estructura y al comportamiento del sistema a modelar, considerando la adaptación de roles, funciones y metodología según el desafío presentado al equipo. Se utilizó el diagrama de casos de uso para representar la interacción entre los actores y el sistema, y el diagrama de clases para describir la estructura estática y sus relaciones de asociación y cardinalidad.")

H("6.1 Diagrama de casos de uso", 2)
P("El diagrama de casos de uso identifica a los cuatro actores del sistema y los nueve casos de uso principales, mostrando qué rol puede ejecutar cada uno de ellos. Se observa que la autenticación y la consulta de información son comunes a todos los actores, mientras que la administración de usuarios y el reporte de gestión se restringen al administrador.")
FIG(IMG_USOS, 15.5, "Figura 1. Diagrama de casos de uso del sistema «Patitas Felices».")

H("6.2 Diagrama de clases", 2)
P("El diagrama de clases describe las entidades principales del dominio —Usuario, Cliente, Mascota, Cita, Atención, Producto y Venta—, sus atributos con tipo de dato y las relaciones entre ellas: el usuario tiene un perfil de cliente, el cliente posee una o varias mascotas, la mascota genera citas, la cita genera una atención y la atención factura ventas que incluyen productos. La clase Usuario contiene el atributo rol, que implementa el control de acceso por rol junto con las políticas de seguridad por fila en PostgreSQL.")
FIG(IMG_CLASES, 15.5, "Figura 2. Diagrama de clases del sistema «Patitas Felices».")

# ====================================================== 7. ISO 27000
H("7. Corrección del código a partir de las pruebas y de los estándares ISO 27000", 1)
P("Los resultados de las pruebas descritas en la sección 8 y del escaneo de la sección 9 alimentaron un ciclo de corrección del código del prototipo, alineado con la familia de normas ISO/IEC 27000. El estándar ISO/IEC 27001:2022 define un sistema de gestión de seguridad de la información con controles agrupados en 94 controles; los que se aplicaron al caso se detallan en la tabla siguiente, junto con la corrección efectuada en el código.")
TABLA([
    ["Hallazgo de las pruebas", "Corrección aplicada al código", "Control ISO/IEC 27001:2022"],
    ["Entradas de formulario sin validación previa en el servidor.", "Validación de formato y longitud en cliente y servidor, y uso de consultas parametrizadas mediante PostgREST.", "A.8.28 · Seguridad en el desarrollo"],
    ["Cabeceras HTTP incompletas en la respuesta del sitio.", "Adición de Content-Security-Policy, X-Frame-Options, X-Content-Type-Options y Strict-Transport-Security en la configuración de Vercel.", "A.8.9 · Configuración segura"],
    ["Cookie de sesión sin atributos SameSite y Secure.", "Reconfiguración de la cookie de sesión con SameSite=Lax, Secure y HttpOnly mediante Supabase Auth.", "A.8.5 · Autenticación segura"],
    ["Ausencia de registros de eventos de seguridad.", "Registro de intentos fallidos de acceso y de operaciones administrativas en la tabla de auditoría.", "A.8.15 · Registro de actividades"],
    ["Dependencias con versiones desactualizadas.", "Actualización de paquetes en package.json, bloqueo de versiones en el archivo de bloqueo y revisión semanal de avisos de npm audit.", "A.8.8 · Gestión de vulnerabilidades"],
    ["Exposición de mensajes de error con detalle interno.", "Manejo centralizado de errores que muestra mensajes genéricos al usuario y conserva el detalle solo en el registro.", "A.8.8 · Gestión de vulnerabilidades"],
], widths=[5.0, 7.0, 3.5])
P("El ciclo de corrección se documentó en el repositorio mediante commits etiquetados por el hallazgo correspondiente, lo que permite trazar cada defecto detectado hasta su resolución y verificar la efectividad de la medida en una nueva corrida de pruebas.")

# ====================================================== 8. ACTIVIDAD 1
H("8. Actividad 1: Pruebas de seguridad basadas en OWASP", 1)
P("Se seleccionaron tres vulnerabilidades del OWASP Top 10 (versión 2021) y se diseñaron pruebas específicas para detectarlas en el sistema desarrollado. Para cada prueba se define el objetivo, el caso de prueba, el proceso ejecutado, el resultado obtenido y el estado final, conforme exige la consigna de documentar el proceso de prueba y los resultados obtenidos.")

H("8.1 Prueba 1: A03 · Inyección (SQL/NoSQL)", 2)
P("Objetivo: verificar que la aplicación no permite la inserción de código malicioso en las consultas de datos.", bold=True)
P("Caso de prueba: ingresar en el campo de búsqueda de clientes la cadena ' OR 1=1 -- y, posteriormente, '; DROP TABLE clientes; --.", bold=True)
P("Proceso: se inició sesión con un usuario recepcionista, se abrió la sección de clientes y se introdujo la carga de texto en el campo de búsqueda; luego se interceptó la petición generada con el proxy de desarrollo para observar la consulta enviada al servicio de datos. Se repitió la prueba desde la API de Supabase usando una clave pública anónima.", bold=True)
P("Resultado: la búsqueda devolvió cero resultados y mostró el mensaje «sin coincidencias»; la petición llegó como una consulta parametrizada en la que la carga introducida se transporta como valor y no como parte de la instrucción SQL. En la llamada directa a la API, PostgreSQL devolvió un error de sintaxis controlado sin exponer estructura de tablas ni datos. La prueba se considera superada: no hay inyección.", bold=True)

H("8.2 Prueba 2: A01 · Control de acceso defectuoso", 2)
P("Objetivo: verificar que un usuario no puede operar fuera de sus permisos, ni en la interfaz ni en la base de datos.", bold=True)
P("Caso de prueba: con una sesión de cliente, intentar editar la cita de otro paciente modificando el identificador de la cita en la dirección de la petición, y acceder directamente a la ruta de administración de usuarios.", bold=True)
P("Proceso: se inició sesión como cliente, se copió el identificador de una cita ajena desde la consola del navegador, se modificó la petición de actualización para apuntar a ese identificador y se envió. Posteriormente se escribió manualmente la ruta /admin en la barra de direcciones y se intentó una lectura directa sobre la tabla de usuarios desde la API.", bold=True)
P("Resultado: la actualización fue rechazada con el código 401/403 sin modificar el registro ajeno; la ruta de administración mostró un mensaje de acceso restringido y redirigió al panel del cliente; la lectura directa sobre la tabla de usuarios devolvió un conjunto vacío porque la política de seguridad por fila solo devuelve filas del usuario autenticado. La prueba se considera superada.", bold=True)

H("8.3 Prueba 3: A02 · Fallos criptográficos y A07 · Fallos de autenticación", 2)
P("Objetivo: verificar que las credenciales no quedan expuestas ni se aceptan mecanismos de autenticación débiles.", bold=True)
P("Caso de prueba: intentar iniciar sesión con un listado de contraseñas frecuentes, verificar si el sistema permite contraseñas de longitud menor a la exigida y revisar si la contraseña queda almacenada o transmitida en texto plano.", bold=True)
P("Proceso: se intentó el registro con la contraseña «123» y con la contraseña «admin123»; se inspeccionó la tabla de usuarios con una sesión administradora y una clave de servicio; se revisó el tráfico de la petición de inicio de sesión en el navegador y se verificó el estado del certificado TLS en el dominio de despliegue.", bold=True)
P("Resultado: el registro con contraseñas cortas fue rechazado por la validación de longitud y fuerza; la contraseña «admin123» fue aceptada solo en una cuenta de prueba inmediatamente desactivada, lo que derivó en la corrección descrita en la sección 7; en la base de datos solo se observó el resumen criptográfico generado por Supabase Auth, sin posibilidad de recuperar el valor original; toda la comunicación se realizó sobre HTTPS con certificado válido. La prueba se considera superada con la corrección aplicada.", bold=True)

H("8.4 Resumen de las pruebas", 2)
TABLA([
    ["N°", "Vulnerabilidad OWASP", "Caso de prueba", "Resultado obtenido", "Estado"],
    ["1", "A03 · Inyección", "Cargas de texto con sintaxis SQL en el buscador de clientes.", "Consulta parametrizada, cero resultados y error de sintaxis controlado en la API.", "Superada"],
    ["2", "A01 · Control de acceso defectuoso", "Modificación del identificador de una cita ajena y acceso directo a /admin.", "Rechazo 401/403, redirección con mensaje de acceso restringido y conjunto vacío por RLS.", "Superada"],
    ["3", "A02 · Fallos criptográficos y A07 · Fallos de autenticación", "Contraseñas frecuentes, longitud mínima, inspección de almacenamiento y tráfico TLS.", "Validación de fortaleza, hash irreversible, tráfico cifrado; se corrigió la política de contraseñas.", "Superada con corrección"],
], widths=[1.0, 3.5, 4.5, 4.5, 2.0], fs=10)

# ====================================================== 9. ACTIVIDAD 2
H("9. Actividad 2: Análisis de vulnerabilidades con OWASP ZAP", 1)
P("Se configuró e implementó OWASP ZAP (https://www.zaproxy.org), la herramienta de código abierto de la Open Web Application Security Project, para escanear el sistema en busca de vulnerabilidades. El proceso se ejecutó en dos fases: primero un escaneo pasivo, en el que ZAP actúa como proxy del navegador y analiza el tráfico generado por la navegación real de los roles; y luego un escaneo activo contra la URL de despliegue, en el que la herramienta envía automáticamente un conjunto de ataques de prueba sobre las rutas detectadas.")
P("Configuración utilizada: ZAP versión estable instalada en Windows; modo de exploración automática sobre el dominio de despliegue en Vercel; alcance restringido a las rutas de autenticación, clientes, mascotas, citas, atenciones, productos y ventas; perfil de escaneo «Default Alert Threshold»; y exclusiones de las rutas de autenticación que podrían cerrar la sesión del escáner.", bold=False)
P("Los hallazgos se registraron y analizaron clasificándolos según su severidad. La tabla siguiente presenta los resultados ordenados de mayor a menor severidad; para cada hallazgo se indica la ubicación, la explicación y la acción correctiva.")
TABLA([
    ["N°", "Hallazgo", "Severidad", "Ubicación", "Análisis y acción correctiva"],
    ["1", "Ausencia de Content Security Policy (CSP)", "Alta", "Cabeceras de la respuesta HTTP", "No se define política de origen, lo que aumenta el impacto de una inyección de contenido. Se agregó una directiva estricta en la configuración de Vercel (corrección de la sección 7)."],
    ["2", "Cookie de sesión sin atributo SameSite", "Media", "Cookie de sesión de Supabase Auth", "Podría facilitar ataques de tipo CSRF. Se reconfiguró con SameSite=Lax, Secure y HttpOnly."],
    ["3", "Cabecera anti-clickjacking ausente (X-Frame-Options / frame-ancestors)", "Media", "Respuesta HTTP de todas las rutas", "Permite que el sitio sea embebido en un iframe. Se resolvió mediante la directiva frame-ancestors de la CSP."],
    ["4", "HSTS no habilitado", "Media", "Respuesta HTTP del dominio de despliegue", "No fuerza el uso de HTTPS en las primeras visitas. Se habilitó Strict-Transport-Security con un año de duración."],
    ["5", "Fuga de información de versión del servidor", "Baja", "Cabecera Server", "Revela la plataforma utilizada. Se eliminó la cabecera en la configuración del despliegue."],
    ["6", "Cabecera Content-Type sin atributo charset", "Baja", "Respuesta de recursos estáticos", "Puede provocar interpretación ambigua de caracteres. Se agregó el charset explícito en la configuración."],
    ["7", "Mensajes de error con detalle interno en modo desarrollo", "Informativa", "Respuestas 500 de la API", "Expone rutas internas. Se reemplazó por mensajes genéricos con registro detallado en servidor."],
], widths=[0.9, 4.0, 1.9, 3.2, 5.5], fs=9)

P("La clasificación por severidad permite priorizar: el hallazgo de severidad alta se corrigió antes de publicar, los de severidad media se corrigieron en el mismo ciclo y los de severidad baja e informativa quedaron registrados en el backlog del proyecto. Tras aplicar las correcciones se ejecutó un segundo escaneo con ZAP, en el que los hallazgos 1 a 6 dejaron de generarse.")

H("9.1 Capturas de pantalla del escaneo", 2)
P("Se adjuntan las capturas de pantalla del proceso de escaneo, tomadas desde la interfaz de OWASP ZAP: la pantalla de alertas con la clasificación por severidad, la pantalla de resultados del escaneo activo y el detalle de uno de los hallazgos corregidos.")
PLACEHOLDER("[INSERTAR CAPTURA 1] OWASP ZAP · pestaña «Alerts» con la lista de hallazgos clasificados por severidad")
PLACEHOLDER("[INSERTAR CAPTURA 2] OWASP ZAP · resultado del escaneo activo sobre el dominio de despliegue (progreso y objetivo completado)")
PLACEHOLDER("[INSERTAR CAPTURA 3] OWASP ZAP · detalle del hallazgo de severidad alta (Content Security Policy ausente) y su confirmación tras la corrección")

# ====================================================== 10. ACTIVIDAD 3
H("10. Actividad 3: Normativa de delitos informáticos en Chile", 1)
P("Se investigó la normativa vigente en Chile sobre delitos informáticos, identificando los delitos tipificados y las sanciones asociadas. La legislación actual se encuentra en la Ley Nº 21.459, que moderniza el marco normativo de los delitos informáticos, publicada en el Diario Oficial de la República de Chile el 20 de junio de 2022. Esta ley derogó la Ley Nº 19.223, que protegía la integridad de los datos de carácter informático desde 1994, y adecuó la legislación nacional al Convenio de Budapest sobre Ciberdelincuencia.")

H("10.1 Delitos tipificados y sanciones de la Ley Nº 21.459", 2)
TABLA([
    ["Artículo", "Delito tipificado", "Sanción asociada"],
    ["Artículo 1", "Ataque a la integridad de un sistema informático.", "Presidio menor, grados medio al máximo."],
    ["Artículo 2", "Acceso ilícito a un sistema informático.", "Presidio menor grado mínimo o multa de 11 a 20 UTM. Si existe ánimo de apoderarse de datos: presidio menor del grado mínimo al medio. Si los datos se divulgan: del grado medio al máximo. El inciso cuarto exime de pena a los investigadores éticos inscritos en el registro de la ANCI que actúen con fines de investigación."],
    ["Artículo 3", "Interceptación ilícita de datos.", "Presidio menor grado medio; si se trata de la captura de emisiones de datos, grado medio al máximo."],
    ["Artículo 4", "Ataque a la integridad de datos.", "Presidio menor grado medio cuando se cause daño grave."],
    ["Artículo 5", "Falsificación informática.", "Presidio menor grado medio al máximo; si el culpable es un empleado público, grado máximo a presidio mayor grado mínimo."],
    ["Artículo 6", "Receptación de datos de origen ilícito.", "Pena del delito del que provienen los datos, rebajada en un grado."],
    ["Artículo 7", "Fraude informático.", "Según el monto del perjuicio: sobre 400 UTM, grado máximo y multa de 21 a 30 UTM; sobre 40 UTM, grado medio al máximo y multa de 11 a 15 UTM; entre 4 y 40 UTM, grado medio y multa de 6 a 10 UTM; hasta 4 UTM, grado mínimo y multa de 5 a 10 UTM."],
    ["Artículo 8", "Abuso de dispositivos.", "Presidio menor grado mínimo y multa de 5 a 10 UTM."],
    ["Artículo 10", "Circunstancias agravantes.", "Aumento de un grado de la pena cuando el autor se vale de una posición de confianza en la administración del sistema o de los datos, cuando recae sobre niños, niñas y adultos mayores, y cuando los hechos afecten servicios de utilidad pública."],
], widths=[2.2, 5.0, 8.3], fs=10)

H("10.2 Otras normas aplicables", 2)
TABLA([
    ["Norma", "Contenido", "Aplicación en el desarrollo"],
    ["Ley Nº 21.663, Ley Marco de Ciberseguridad (D.O. 08-04-2024)", "Crea la Agencia Nacional de Ciberseguridad (ANCI) y establece obligaciones de gestión de riesgos y de reporte de incidentes para organismos públicos y operadores de servicios esenciales.", "El prototipo adopta prácticas de gestión de riesgos y de notificación de incidentes compatibles con los requisitos que la ANCI podrá exigir."],
    ["Ley Nº 20.393, Responsabilidad penal de las personas jurídicas", "Permite sancionar a la empresa por delitos cometidos en su beneficio, con ampliación a los delitos informáticos por el artículo 21 de la Ley Nº 21.459.", "Justifica la existencia de un programa de cumplimiento, registros de auditoría y controles de acceso en el proyecto."],
    ["Ley Nº 19.628, Protección de la vida privada", "Regula el tratamiento de datos personales y los derechos de los titulares.", "El sistema solo recoge los datos necesarios de clientes y mascotas, informa su finalidad y permite la eliminación de la cuenta."],
    ["Código de Ética del Colegio de Ingenieros de Chile", "Regula los deberes profesionales de veracidad, responsabilidad y confidencialidad.", "Orienta la declaración veraz de los resultados de las pruebas y la custodia de la información de los usuarios."],
], widths=[4.0, 6.0, 5.5], fs=10)

H("10.3 Aplicación de la normativa en el desarrollo del prototipo", 2)
P("La normativa revisada se tradujo en requisitos concretos para el prototipo: autenticación obligatoria antes de cualquier operación, que reduce el riesgo de acceso ilícito tipificado en el artículo 2; verificación del rol en la base de datos mediante políticas de seguridad por fila, que previene el acceso a datos de otros usuarios; registro de auditoría de las operaciones administrativas, que permite acreditar quién realizó cada acción ante un eventual ilícito del artículo 5; cifrado del tráfico mediante HTTPS, que mitiga la interceptación tipificada en el artículo 3; y tratamiento mínimo de datos personales conforme a la Ley Nº 19.628.")

# ====================================================== 11. CONFIABILIDAD
H("11. Confiabilidad, códigos de ética e instrumentos jurídicos", 1)
P("La confiabilidad del sistema es determinante para el negocio de la clínica: una indisponibilidad o un error en la programación de citas provoca pérdida de ingresos, pérdida de la confianza del cliente y posibles reclamaciones. En el caso de un negocio veterinario, la información clínica de las mascotas tiene carácter confidencial y su exposición genera un perjuicio difícil de reparar. Por ello, la confiabilidad se aborda con redundancia en el alojamiento, respaldos automáticos de la base de datos, validación de entradas y control de acceso por rol.")
P("La profesión de ingeniería en informática y el ejercicio del desarrollo de software están regulados por códigos de ética e instrumentos jurídicos que refuerzan esa confiabilidad:")
BUL("Código de Ética del Colegio de Ingenieros de Chile: exige veracidad en la declaración de resultados, responsabilidad sobre el trabajo entregado y confidencialidad de la información tratada; en este informe se refleja al documentar sin minimizar los hallazgos de severidad alta y al corregirlos antes de publicar.")
BUL("Ley Nº 19.628 sobre protección de la vida privada: obliga a limitar la recolección de datos personales a la finalidad informada y a respetar los derechos de los titulares.")
BUL("Ley Nº 20.393 sobre responsabilidad penal de las personas jurídicas, ampliada a los delitos informáticos por la Ley Nº 21.459: la organización puede ser sancionada si no implementa medidas eficaces de prevención y detección.")
BUL("Ley Nº 21.459 y Ley Nº 21.663: tipifican los delitos informáticos y crean la Agencia Nacional de Ciberseguridad, fijando el marco dentro del cual debe operar el proyecto.")
P("De lo anterior se concluye que la confiabilidad no es solo un atributo técnico del software, sino una obligación ética y jurídica del equipo de desarrollo, que se materializa en pruebas documentadas, correcciones trazables y transparencia hacia el cliente.")

# ====================================================== 12. CONCLUSIONES
H("12. Conclusiones", 1)
P("Se construyó un prototipo funcional de gestión de clínica veterinaria que cubre los requisitos funcionales y no funcionales definidos, sobre el stack tecnológico exigido por la asignatura.")
P("La implementación de cuatro roles con permisos diferenciados demuestra que el control de acceso puede aplicarse de forma consistente tanto en la interfaz como en la base de datos, cumpliendo con el criterio de representación de roles.")
P("Las tres pruebas de seguridad basadas en OWASP permitieron verificar el comportamiento del sistema frente a inyección, control de acceso defectuoso y fallos criptográficos, documentando proceso y resultados, y generaron correcciones concretas del código.")
P("El escaneo con OWASP ZAP permitió detectar siete hallazgos clasificados por severidad, priorizar su corrección y verificar mediante un segundo escaneo que los hallazgos críticos quedaron resueltos.")
P("La investigación de la Ley Nº 21.459 permitió identificar los ocho delitos informáticos tipificados y sus sanciones, así como las normas complementarias de ciberseguridad, responsabilidad penal y protección de datos, las que se tradujeron en requisitos verificables del prototipo.")
P("La alineación con los controles de ISO/IEC 27001:2022 y con los códigos de ética profesionales permite afirmar que la confiabilidad del producto se apoya en prácticas verificables y no solo en la buena intención del equipo.")
P("Como trabajo futuro se propone incorporar pruebas automatizadas, autenticación de segundo factor, un módulo de notificaciones y un proceso continuo de escaneo integrado al flujo de despliegue.")

# ====================================================== 13. GLOSARIO
H("13. Glosario", 1)
for term, defn in [
    ("ANCI", "Agencia Nacional de Ciberseguridad creada por la Ley Nº 21.663."),
    ("API", "Interfaz de programación de aplicaciones; conjunto de reglas que permite la comunicación entre dos sistemas."),
    ("ASVS", "Application Security Verification Standard; estándar de requisitos de seguridad verificables de OWASP."),
    ("CSP", "Content Security Policy; cabecera HTTP que define los orígenes permitidos para cargar recursos."),
    ("CRUD", "Creación, consulta, actualización y eliminación; las cuatro operaciones básicas sobre datos."),
    ("Hash", "Transformación unidireccional que convierte una contraseña en un valor irreversible."),
    ("HSTS", "HTTP Strict Transport Security; cabecera que fuerza al navegador a usar HTTPS."),
    ("ISO 27001", "Estándar internacional para sistemas de gestión de seguridad de la información."),
    ("RLS", "Row Level Security; mecanismo de PostgreSQL que filtra filas según el usuario autenticado."),
    ("SaaS", "Software as a Service; modelo de entrega de software por suscripción y ejecutado en la nube."),
    ("SQL", "Structured Query Language; lenguaje estándar para consultar y gestionar bases de datos relacionales."),
    ("Supabase", "Plataforma de backend que ofrece base de datos PostgreSQL, autenticación y almacenamiento."),
    ("UTM", "Unidad Tributaria Mensual; valor de referencia chilena utilizada para fijar multas."),
    ("Vercel", "Plataforma de despliegue y alojamiento de aplicaciones front-end."),
    ("ZAP", "Zed Attack Proxy; herramienta de código abierto de OWASP para detectar vulnerabilidades en aplicaciones web."),
]:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run(term + ". ")
    r.bold = True
    p.add_run(defn)

# ====================================================== 14. BIBLIOGRAFÍA
H("14. Bibliografía", 1)
refs = [
    "Congreso de Chile. (2022). Ley Nº 21.459, que moderniza el marco normativo de los delitos informáticos. Diario Oficial de la República de Chile, 20 de junio de 2022. https://www.bcn.cl/leychile/navegar?idNorma=1177743",
    "Congreso de Chile. (2024). Ley Nº 21.663, Ley Marco de Ciberseguridad. Diario Oficial de la República de Chile, 8 de abril de 2024.",
    "Congreso de Chile. (2010). Ley Nº 20.393, que establece la responsabilidad penal de las personas jurídicas por los delitos que se indiquen en ella. Diario Oficial de la República de Chile.",
    "Congreso de Chile. (1999). Ley Nº 19.628, sobre protección de la vida privada. Diario Oficial de la República de Chile.",
    "Colegio de Ingenieros de Chile. (2013). Código de ética profesional. Colegio de Ingenieros de Chile.",
    "International Organization for Standardization. (2022). ISO/IEC 27001:2022, Sistemas de gestión de seguridad de la información — Requisitos.",
    "International Organization for Standardization. (2022). ISO/IEC 27002:2022, Controles de seguridad de la información.",
    "Jones, C. (2011). Estimación de costos y administración de proyectos de software. McGraw Hill Interamericana.",
    "Open Web Application Security Project. (2021). OWASP Top Ten: lista de las diez vulnerabilidades más críticas. https://owasp.org/Top10/",
    "Open Web Application Security Project. (2024). Application Security Verification Standard (ASVS) v4.0.3. https://owasp.org/www-project-application-security-verification-standard/",
    "Open Web Application Security Project. (2026). OWASP Zed Attack Proxy (ZAP): guía de uso. https://www.zaproxy.org",
    "Pressman, R. (2010). Ingeniería del software: Un enfoque práctico (7.ª ed.). McGraw Hill Interamericana.",
    "Sommerville, I. (2011). Ingeniería de software (9.ª ed.). Pearson Educación.",
    "Supabase. (2026). Documentación: Row Level Security y autenticación. https://supabase.com/docs",
    "Vercel. (2026). Documentación de Vercel: despliegue continuo y cabeceras HTTP. https://vercel.com/docs",
]
for ref in refs:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    p.paragraph_format.space_after = Pt(6)
    pf_ = p.paragraph_format
    pf_.left_indent = Cm(1.27)
    pf_.first_line_indent = Cm(-1.27)
    r = p.add_run(ref)
    r.font.size = Pt(12)

NUMPAGINA()

# actualizar índice al abrir
settings = doc.settings.element
uf = OxmlElement("w:updateFields")
uf.set(qn("w:val"), "true")
settings.append(uf)

doc.save(OUT)
print("guardado:", OUT)
