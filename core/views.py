from django.shortcuts import render

WHATSAPP = '50251815595'

HERO_SLIDES = [
    {'img': 'core/img/hero-atencion.jpg', 'tag': 'Si ahorras hoy, tendrás para mañana', 'title': 'Atención humana para toda tu familia'},
    {'img': 'core/img/hero-equipo.jpg', 'tag': 'Desde 1990', 'title': 'Una cooperativa construida por su comunidad'},
    {'img': 'core/img/edificio.jpg', 'tag': 'Edificio corporativo', 'title': 'Creciendo contigo en Barraneché'},
    {'img': 'core/img/hero-asociada.jpg', 'tag': 'Asóciate', 'title': 'Sé parte de los dueños, con voz y voto'},
]

PRODUCTOS = [
    {'titulo': 'Créditos', 'desc': 'Vehículo, vivienda, terreno, comercio, agricultura y más.', 'img': 'core/img/credito.jpg', 'cta': 'Ver líneas', 'href': '/creditos/'},
    {'titulo': 'Ahorro', 'desc': 'Ahorro corriente desde Q25.00 y plazo fijo hasta 10% anual.', 'img': 'core/img/ahorro.jpg', 'cta': 'Ver tasas', 'href': '/ahorro/'},
    {'titulo': 'Tarjeta VISA', 'desc': 'Compras seguras y retiros en más de 2,700 cajeros 5B.', 'img': 'core/img/visa.jpg', 'cta': 'Conocer beneficios', 'href': '/visa/'},
    {'titulo': 'Remesas', 'desc': 'Cobra tus remesas en cualquiera de nuestras agencias.', 'img': 'core/img/remesas.jpg', 'cta': 'Ver agencias', 'href': '/agencias/'},
    {'titulo': 'Agencias', 'desc': 'Atención cercana en Totonicapán, San Marcos y Huehuetenango.', 'img': 'core/img/edificio.jpg', 'cta': 'Ver ubicaciones', 'href': '/agencias/'},
]

CREDITOS = ['Compra de terreno', 'Gastos personales', 'Compra de vehículo', 'Comercio',
            'Consolidación de deudas', 'Construcción o remodelación de vivienda', 'Agricultura']

AHORROS = [
    {'nombre': 'Plazo fijo', 'minimo': 'Q1,000.00', 'tasa': '10%', 'detalle': ['3 meses: 7%', '6 meses: 8%', '1 año: 10%']},
    {'nombre': 'Acumulativo', 'minimo': 'Q1,000.00', 'tasa': '7.5%', 'detalle': ['6 meses: 6.5%', '1 año: 7.5%']},
    {'nombre': 'Corriente', 'minimo': 'Q25.00', 'tasa': '3%', 'detalle': ['3% anual', 'Capitalizable trimestral']},
    {'nombre': 'Infantil', 'minimo': 'Q25.00', 'tasa': '3%', 'detalle': ['3% anual', 'Capitalizable trimestral']},
]

REQUISITOS = [
    {'icon': 'id', 'titulo': 'Identificación (DPI)', 'desc': 'Documento vigente original.'},
    {'icon': 'coin', 'titulo': 'Cuenta aportación', 'desc': 'Q110.00'},
    {'icon': 'doc', 'titulo': 'Recibo de servicio', 'desc': 'Factura de luz, agua o teléfono.'},
    {'icon': 'piggy', 'titulo': 'Ahorro corriente', 'desc': 'Q25.00'},
]

BENEFICIOS = ['ben-ahorros', 'ben-seguro', 'ben-premios', 'ben-vida', 'ben-prestamos',
              'ben-estados', 'ben-sorteos', 'ben-asambleas', 'ben-mobiliario']

AGENCIAS = [
    {'n': 1, 'nombre': 'Agencia Central', 'dir': 'Calle Principal, Aldea Barraneché, Totonicapán', 'img': 'ag-central', 'nota': 'Edificio administrativo'},
    {'n': 2, 'nombre': 'Agencia Supermercado', 'dir': 'Calle Principal, Aldea Barraneché, Totonicapán', 'img': 'ag-supermercado', 'nota': 'Supermercado y salón de eventos en alquiler'},
    {'n': 3, 'nombre': 'Agencia La Esperanza', 'dir': 'Aldea La Esperanza, Totonicapán', 'img': 'ag-esperanza'},
    {'n': 4, 'nombre': 'Agencia Chimente', 'dir': 'Aldea Chimente, Totonicapán', 'img': 'ag-chimente'},
    {'n': 5, 'nombre': 'Agencia Totonicapán', 'dir': 'Municipio de Totonicapán, a un costado de la terminal de buses', 'img': 'ag-totonicapan'},
    {'n': 6, 'nombre': 'Agencia San Rafael P.C.', 'dir': 'Calle Concepción, San Rafael Pie de la Cuesta, San Marcos', 'img': 'ag-sanrafael'},
    {'n': 7, 'nombre': 'Agencia La Concordia', 'dir': 'Aldea La Concordia, Totonicapán', 'img': 'ag-concordia'},
    {'n': 8, 'nombre': 'Agencia San Pedro Soloma', 'dir': 'San Pedro Soloma, Huehuetenango', 'img': None},
    {'n': 9, 'nombre': 'Agencia San Juan Ixcoy', 'dir': 'San Juan Ixcoy, Huehuetenango', 'img': None},
]

RESPALDO = ['inacop', 'ingecop', 'fedecope', 'confecoac', 'sat']


def home(request):
    return render(request, 'core/home.html', {
        'page': 'home',
        'whatsapp': WHATSAPP,
        'hero_slides': HERO_SLIDES,
        'productos': PRODUCTOS,
        'creditos': CREDITOS,
        'ahorros': AHORROS,
        'requisitos': REQUISITOS,
        'beneficios': BENEFICIOS,
        'agencias': AGENCIAS,
        'respaldo': RESPALDO * 2,  # duplicado para el marquee infinito
    })


# ---------- Créditos ----------
# Tasa referencial para la calculadora (de la propuesta de diseño): CONFIRMAR con la cooperativa.
TASA_MENSUAL_REF = 1.25

LINEAS_CREDITO = [
    {'slug': 'vehiculo', 'tag': 'Crédito vehículo', 'titulo': 'Estrena tu vehículo propio o de trabajo',
     'desc': 'Financiamos vehículos nuevos o usados para tu familia o tu negocio, con seguro sobre préstamo incluido.'},
    {'slug': 'vivienda', 'tag': 'Crédito vivienda', 'titulo': 'Construye o remodela tu hogar',
     'desc': 'Haz realidad la casa que sueñas: construcción nueva, ampliación o remodelación.'},
    {'slug': 'terreno', 'tag': 'Compra de terreno', 'titulo': 'Asegura el terreno para tu futuro',
     'desc': 'Invierte en tu patrimonio con un crédito para comprar el terreno que necesitas.'},
    {'slug': 'comercio', 'tag': 'Crédito comercio', 'titulo': 'Haz crecer tu negocio',
     'desc': 'Capital de trabajo para surtir tu tienda, ampliar tu local o emprender algo nuevo.'},
    {'slug': 'agricultura', 'tag': 'Crédito agrícola', 'titulo': 'Impulsa tu cosecha',
     'desc': 'Apoyo para siembra, insumos y mejoras de tu producción agrícola.'},
    {'slug': 'deudas', 'tag': 'Consolidación de deudas', 'titulo': 'Une tus deudas en una sola cuota',
     'desc': 'Ordena tus finanzas: reúne tus deudas en un solo crédito y paga con tranquilidad.'},
    {'slug': 'personales', 'tag': 'Gastos personales', 'titulo': 'Para lo que necesites, cuando lo necesites',
     'desc': 'Estudios, salud, viajes o imprevistos: te apoyamos con un crédito a tu medida.'},
]

BENEFICIOS_CREDITO = [
    'Atractiva tasa de interés sobre saldos',
    'Seguro sobre préstamo totalmente gratuito',
    'Pagos extraordinarios cuando quieras',
    'Cancelación anticipada sin penalización',
    'Consultas, pagos y control desde FEDEAPP',
]

REQUISITOS_CREDITO = [
    {'icon': 'join', 'titulo': 'Ser asociado', 'desc': 'Asóciate con Q110.00 de aportación.'},
    {'icon': 'doc', 'titulo': 'Documento de garantía', 'desc': 'Escritura de terreno.'},
    {'icon': 'id', 'titulo': 'DPI vigente', 'desc': 'Documento personal de identificación.'},
    {'icon': 'doc', 'titulo': 'Recibo de servicio', 'desc': 'Luz, agua o teléfono.'},
]


def creditos(request):
    return render(request, 'core/creditos.html', {
        'page': 'creditos',
        'whatsapp': WHATSAPP,
        'lineas': LINEAS_CREDITO,
        'beneficios': BENEFICIOS_CREDITO,
        'requisitos': REQUISITOS_CREDITO,
        'tasa': TASA_MENSUAL_REF,
    })


def _page(template, page):
    def view(request):
        return render(request, f'core/{template}.html', {
            'page': page, 'whatsapp': WHATSAPP, 'ahorros': AHORROS, 'agencias': AGENCIAS,
        })
    return view


visa = _page('visa', 'visa')


# ---------- Quiénes somos (fuente: copeba.com.gt/?page_id=1625) ----------
# Texto completo de la página original; solo se corrigió ortografía y puntuación.
HISTORIA = [
    {'eyebrow': '11 de septiembre de 1990', 'titulo': 'Conoce nuestra historia', 'img': 'core/img/qs-primera-tienda.jpg',
     'alt': 'Primera tienda de la cooperativa con vecinos de Barraneché', 'parrafos': [
        'Los fundadores se reunieron con el propósito de fundar una cooperativa en la comunidad, ya que en ese entonces no existía. Después de varias reuniones, los promotores de salud, junto con el estudiante practicante de medicina y el técnico de salud rural, se reunieron el 11 de septiembre con 27 vecinos de la comunidad para celebrar la primera asamblea general, y decidieron fundar una cooperativa de consumo diario básico.',
        'El 16 de octubre de 1990 se instaló la primera venta de artículos de consumo básico, con un capital de tres mil quetzales (Q3,000.00) aportado por los 35 socios fundadores de la cooperativa. Se instaló en la casa de la asociada Manuela María Aguilar Tumax, donde permaneció 5 años.',
    ]},
    {'eyebrow': '1991 – 1993', 'titulo': 'Registro de la cooperativa', 'img': 'core/img/qs-registro.jpg',
     'alt': "Actividad navideña frente a la Cooperativa Integral de Consumo Junelik K'aslik Tinimit", 'parrafos': [
        'El 25 de abril de 1991 se inscribió en el Registro del Instituto Nacional de Cooperativas (INACOP), en la Ciudad Capital, bajo el número 175, libro 1, folio 175 de Inscripción de Cooperativas de Consumo.',
        "El 6 de octubre de 1993 se compró un predio de terreno de una cuerda, con aportación adicional y préstamo de los asociados, donde se construyó la nueva sede central de la Cooperativa Integral de Ahorro y Crédito \"Junelik K'aslik Tinimit Barraneché\", R.L. (Pueblo siempre vivo), COPEBA, R.L.",
    ]},
    {'eyebrow': '1994 – 2013', 'titulo': 'Construcción de la cooperativa', 'img': 'core/img/qs-construccion.jpg',
     'alt': 'Equipo de COPEBA frente a la sede', 'parrafos': [
        'El 28 de noviembre de 1994 se inició la construcción del primer local de la cooperativa, con la colaboración de la directiva, asociados activos y algunos vecinos voluntarios de la comunidad, con material de adobe y techo de lámina. Se inauguró el 28 de febrero de 1995.',
        'El 1 de junio de 1995 se trasladaron las ventas al nuevo local de la cooperativa.',
        'El 13 de agosto de 2013 se sentó la primera piedra para la construcción del nuevo edificio de la cooperativa, dando trabajo directo e indirecto a 10 socios de la cooperativa por más de un año, hasta culminar con su inauguración.',
    ]},
    {'eyebrow': '2014', 'titulo': 'Cambio de actividad y nombre', 'img': 'core/img/qs-cambio-nombre.webp',
     'alt': 'Edificio de COPEBA, R.L.', 'parrafos': [
        'El 30 de agosto de 2014 se realizó una asamblea general extraordinaria para tratar la reforma de los estatutos de la cooperativa. El motivo principal fue cambiar de actividad principal y de nombre: pasar de consumo diario a ahorro y crédito.',
        "El cambio de actividad y nombre se publicó en el diario oficial y en otro de mayor circulación del país el 3 de septiembre de 2014. El 10 de octubre de 2014 se aprobó la adopción de estatutos, y quedó oficialmente registrada en INACOP, en la Ciudad Capital, en el libro 01, folio No. 133, registro No. 193, con el nombre Cooperativa Integral de Ahorro y Crédito \"Junelik K'aslik Tinimit Barraneché\", Responsabilidad Limitada, que se identifica como COPEBA, R.L.",
    ]},
    {'eyebrow': 'Una nueva etapa', 'titulo': 'Nuevo edificio corporativo', 'img': 'core/img/qs-nuevo-edificio.webp',
     'alt': 'Diseño del nuevo edificio corporativo de COPEBA, R.L.', 'parrafos': [
        'Con la inauguración de este nuevo edificio, COPEBA, R.L. reafirma su compromiso de seguir creciendo y fortaleciéndose como una institución financiera sólida y confiable al servicio de su comunidad.',
        'Este hito marca el inicio de una nueva etapa en la historia de la cooperativa, llena de oportunidades y desafíos que serán enfrentados con la misma pasión y determinación que han caracterizado a COPEBA, R.L. desde sus inicios.',
    ]},
]

PRINCIPIOS = [
    {'titulo': 'Igualdad de derechos y obligaciones', 'desc': 'Todos los asociados tienen los mismos derechos y obligaciones dentro de la cooperativa. Cada socio contribuye de acuerdo con sus posibilidades y recibe beneficios de manera equitativa; la igualdad de obligaciones garantiza que todos los miembros asuman responsabilidades compartidas.'},
    {'titulo': 'Adhesión y retiro voluntario', 'desc': 'Las cooperativas son organizaciones abiertas a todas las personas que deseen unirse y utilizar sus servicios. De igual manera, un socio puede retirarse de la cooperativa en cualquier momento, siempre y cuando cumpla con los requisitos establecidos. Este principio fomenta la libertad de asociación y la autonomía de los miembros.'},
    {'titulo': 'Neutralidad política y religiosa', 'desc': 'Las cooperativas son organizaciones autónomas que no están afiliadas a ningún partido político o religión. Este principio garantiza que las decisiones se tomen con base en los intereses de la cooperativa y de sus miembros, sin influencias externas.'},
    {'titulo': 'Integración de la cooperativa', 'desc': 'La integración de la cooperativa implica establecer relaciones con otras organizaciones cooperativas y participar en redes y asociaciones cooperativas. Este principio promueve la solidaridad y el desarrollo sostenible.'},
]

VALORES = ['Responsabilidad', 'Respeto', 'Calidad', 'Democracia', 'Servicio', 'Trabajo en equipo',
           'Coherencia', 'Honestidad', 'Solidaridad', 'Diversidad', 'Participación', 'Superación']

# Nombres según la página original (se corrigieron mayúsculas y la grafía de Gutiérrez; se quitó un nombre repetido).
FUNDADORES = [
    'Santos Clemente Gutiérrez Lacán', 'José Julián Tzoc Toyom', 'Víctor Sulugui Tax', 'Andrés Carlos Toyom Tahay',
    'Pedro Ciriaco Vázquez Guinea', 'Juan Santos Tax Aguilar', 'Crispín Gutiérrez Sapón', 'Camilo Ramón García Talé',
    'Miguel Fulgencio García Tzuban †', 'Pantaleón Daniel Toyom Cúa', 'Leoncio Pablo García Talé', 'Salomé Tzoc Lacán',
    'Leocadio José Tumax Alvarado', 'Víctor Ajpacaja Tax', 'Corazón Cruz Vázquez de Aguilar', 'Alberto Tumax Alvarado',
    'Santos Feliciano Tzoc García', 'Basilio Dionicio Gutiérrez Sapón', 'Juan Patricio Gutiérrez Sapón',
    'Cipriano Diego Canastuj Yax', 'Obispo Gutiérrez Sapón', 'Mateo Felipe Tax García', 'Jesús José Gutiérrez Lacán',
    'Bartolomé Vázquez Castro', 'Salvador Adrián Gutiérrez Talé', 'Antonio Obispo García Casía', 'Pedro Tax Gutiérrez',
    'Obispo Miguel Gutiérrez Chaclán', 'Valerio Lucas Tumax Gutiérrez', 'Santa María Pérez Tax',
    'Manuel María Aguilar Tumax', 'José Rafael Tzoc García',
]


def nosotros(request):
    return render(request, 'core/nosotros.html', {
        'page': 'nosotros', 'whatsapp': WHATSAPP, 'historia': HISTORIA, 'principios': PRINCIPIOS,
        'valores': VALORES, 'fundadores': FUNDADORES,
    })


# ---------- Ahorro ----------
CUENTAS_AHORRO = [
    {'icon': 'piggy', 'nombre': 'Ahorro Corriente', 'dato': 'Apertura Q25.00', 'tasa': '3% anual',
     'desc': 'Disponibilidad inmediata en agencias y con tu Tarjeta de Débito VISA. Capitalizable trimestral.', 'cta': 'Abrir cuenta'},
    {'icon': 'credit', 'nombre': 'Plazo Fijo', 'dato': 'Hasta 10% anual', 'tasa': 'Mínimo Q1,000.00',
     'desc': 'Haz crecer tu capital: 7% a 3 meses, 8% a 6 meses y 10% a 1 año.', 'cta': 'Consultar tasas'},
    {'icon': 'coin', 'nombre': 'Ahorro Acumulativo', 'dato': 'Hasta 7.5% anual', 'tasa': 'Mínimo Q1,000.00',
     'desc': 'Ahorra con constancia: 6.5% a 6 meses y 7.5% a 1 año.', 'cta': 'Empezar a ahorrar'},
    {'icon': 'users', 'nombre': 'Ahorro Infantil', 'dato': 'Apertura Q25.00', 'tasa': '3% anual',
     'desc': 'Enseña a tus hijos el valor del ahorro desde pequeños. Capitalizable trimestral.', 'cta': 'Abrir cuenta infantil'},
]

REQ_ADULTOS = ['DPI', 'Recibo de luz, agua o teléfono', 'Aportación de Q110.00', 'Ahorro corriente de Q25.00']
REQ_NINOS = ['DPI del encargado', 'Recibo de luz, agua o teléfono', 'Certificado de nacimiento',
             'Aportación de Q30.00', 'Ahorro infantil de Q25.00']


# (imagen en core/img/, texto de la imagen para lectores de pantalla)
BEN_AHORRO = [
    ('ben-premios', 'Premios al instante: al apertura o incremento recibirás un regalo al instante por tus ahorros'),
    ('ben-seguro', 'Enfermedades terminales: adelanto del 35% del seguro de vida gratuita'),
    ('ben-ahorros', 'Ahorros: las mejores tasas de intereses a nivel nacional'),
    ('ben-vida', 'Seguro de vida gratis: por muerte natural y suicidio de Q10,000.00'),
]
BEN_ASOCIARTE = [
    ('ben-estados', 'Accesos a estados de cuentas cuando lo requiera'),
    ('ben-asambleas', 'Participación en asambleas'),
    ('ben-mobiliario', 'Mobiliario: uso de toldos, escenarios, vehículos, carrileras e inflables, sujeto a disponibilidad de su agencia'),
    ('ben-prestamos', 'Accesos a préstamos'),
    ('ben-sorteos', 'Participación en sorteos vigentes'),
]


def ahorro(request):
    return render(request, 'core/ahorro.html', {
        'page': 'ahorro', 'whatsapp': WHATSAPP, 'cuentas': CUENTAS_AHORRO, 'ahorros': AHORROS,
        'req_adultos': REQ_ADULTOS, 'req_ninos': REQ_NINOS,
        # duplicados: el carrusel infinito necesita más tarjetas de las que se ven a la vez
        'ben_ahorro': BEN_AHORRO * 2, 'ben_asociarte': BEN_ASOCIARTE * 2,
    })


# ---------- Agencias ----------
# Si se agregan coordenadas exactas ('coords': 'lat,lng'), los mapas las usan en lugar de la búsqueda por texto.
COORDS = {1: '14.8251043,-91.2253317'}


def agencias(request):
    from urllib.parse import quote
    items = []
    for a in AGENCIAS:
        dest = COORDS.get(a['n']) or f"Cooperativa COPEBA {a['dir']}, Guatemala"
        q = quote(dest)
        items.append({**a,
            'gmaps': f'https://www.google.com/maps/dir/?api=1&destination={q}',
            'amaps': f'https://maps.apple.com/?daddr={q}',
            'embed': f'https://maps.google.com/maps?q={q}&z=15&output=embed',
        })
    return render(request, 'core/agencias.html', {'page': 'agencias', 'whatsapp': WHATSAPP, 'agencias': items})


# ---------- Asóciate ----------
from django.contrib import messages
from django.shortcuts import redirect
from .forms import PreafiliacionForm


def asociate(request):
    # La Agencia Supermercado es solo una caja junto a la Central: no se ofrece para afiliación.
    nombres = [a['nombre'] for a in AGENCIAS if a['nombre'] != 'Agencia Supermercado']
    form = PreafiliacionForm(request.POST or None, agencias=nombres)
    if request.method == 'POST' and form.is_valid():
        p = form.save()
        messages.success(request, f'¡Gracias, {p.nombre.split()[0]}! Recibimos tu solicitud. Te contactaremos al {p.telefono[:4]}-{p.telefono[4:]} para agendar tu cita en {p.agencia}.')
        return redirect('asociate')
    return render(request, 'core/asociate.html', {
        'page': 'asociate', 'whatsapp': WHATSAPP, 'form': form, 'requisitos': REQUISITOS,
    })
