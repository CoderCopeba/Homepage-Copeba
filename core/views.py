from django.shortcuts import render

WHATSAPP = '50251815595'

HERO_SLIDES = [
    {'img': 'core/img/foto-cajas.jpg', 'tag': 'Si ahorras hoy, tendrás para mañana', 'title': 'Atención humana para toda tu familia'},
    {'img': 'core/img/hero-equipo.jpg', 'tag': 'Desde 1990', 'title': 'Una cooperativa construida por su comunidad'},
    {'img': 'core/img/hero-edificio.jpg', 'tag': 'Edificio corporativo', 'title': 'Creciendo contigo en Barraneché'},
    {'img': 'core/img/qs-edificio-real.jpg', 'tag': 'Nuevo edificio corporativo', 'title': 'Más espacio para atenderte mejor'},
    {'img': 'core/img/qs-equipo-1994.jpg', 'tag': 'Nuestro equipo', 'title': 'Colaboradores comprometidos contigo'},
    {'img': 'core/img/hero-asociada.webp', 'tag': 'Asóciate', 'title': 'Sé parte de los dueños, con voz y voto'},
]

PRODUCTOS = [
    {'titulo': 'Créditos', 'desc': 'Vehículo, vivienda, terreno, comercio, agricultura y más.', 'img': 'core/img/credito.jpg', 'cta': 'Ver líneas', 'href': '/creditos/'},
    {'titulo': 'Ahorro', 'desc': 'Ahorro corriente desde Q25.00 y plazo fijo hasta 10% anual.', 'img': 'core/img/ahorro.png', 'cta': 'Ver tasas', 'href': '/ahorro/'},
    {'titulo': 'Tarjeta VISA', 'desc': 'Compras seguras y retiros en más de 2,700 cajeros 5B.', 'img': 'core/img/visa.png', 'cta': 'Conocer beneficios', 'href': '/visa/'},
    {'titulo': 'Remesas', 'desc': 'Cobra tus remesas en cualquiera de nuestras agencias.', 'img': 'core/img/remesas.jpg', 'cta': 'Ver agencias', 'href': '/agencias/'},
    {'titulo': 'Agencias', 'desc': 'Atención cercana en Totonicapán, San Marcos y Huehuetenango.', 'img': 'core/img/edificio.webp', 'cta': 'Ver ubicaciones', 'href': '/agencias/'},
]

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


# 'n' es el código oficial de la agencia (el código 2 ya no se usa).
AGENCIAS = [
    {'n': 1, 'nombre': 'Agencia Central', 'dir': 'Calle Principal, Aldea Barraneché, Totonicapán, frente al antiguo edificio de COPEBA', 'img': 'ag-central2', 'nota': 'Edificio administrativo'},
    {'n': 3, 'nombre': 'Agencia La Esperanza', 'dir': 'Aldea La Esperanza, Totonicapán', 'img': 'ag-esperanza2'},
    {'n': 4, 'nombre': 'Agencia Chimente', 'dir': 'Calle Principal, Aldea Chimente, Totonicapán', 'img': 'ag-chimente2'},
    {'n': 5, 'nombre': 'Agencia Totonicapán', 'dir': 'Municipio de Totonicapán, a un costado de la terminal de buses', 'img': 'ag-totonicapan2'},
    {'n': 6, 'nombre': 'Agencia San Rafael Pie de la Cuesta', 'dir': 'Calle principal del cantón Concepción, San Rafael Pie de la Cuesta, San Marcos', 'img': 'ag-sanrafael2'},
    {'n': 7, 'nombre': 'Agencia La Concordia', 'dir': 'Aldea La Concordia, Totonicapán', 'img': 'ag-concordia2'},
    {'n': 8, 'nombre': 'Agencia San Pedro Soloma', 'dir': 'San Pedro Soloma, Huehuetenango', 'img': 'ag-soloma'},
    {'n': 9, 'nombre': 'Agencia San Juan Ixcoy', 'dir': 'San Juan Ixcoy, Huehuetenango', 'img': 'ag-ixcoy'},
]

# Asesores por agencia (teléfono a 8 dígitos). Las agencias sin asesores muestran los
# contactos generales mientras se completan los datos.
ASESORES = {
    'Agencia Central': [
        ('Felipe Otoniel Saquic Cochoy', '34823212'),
        ('Byron Santiago Gutiérrez Aguilar', '53950648'),
        ('William Leonardo García Tax', '53930846'),
        ('Mardoqueo Francisco Esún Menchú', '39623903'),
        ('Carlos Antonio Daniel Sulugui Vicente', '37643495'),
    ],
    'Agencia La Esperanza': [
        ('Ottoniel Francisco Álvarez Barreno', '37644552'),
        ('Rodolfo José Lacán Menchú', '30937399'),
    ],
    'Agencia La Concordia': [
        ('Ottoniel Francisco Álvarez Barreno', '37644552'),
    ],
    'Agencia San Rafael Pie de la Cuesta': [
        ('Luis Alberto García Barrios', '37607407'),
        ('Carlos Galindo Agustín Guzmán', '56524115'),
    ],
    'Agencia Chimente': [
        ('Axel Misael Ajché Sapón', '37641796'),
    ],
    'Agencia Totonicapán': [
        ('Jimmy Estuardo Gutiérrez Tzul', '37647298'),
    ],
    'Agencia San Pedro Soloma': [
        ('José Samuel Osorio Tomás', '30937492'),
    ],
    # Número de la agencia; el nombre del asesor se agrega cuando esté asignado.
    'Agencia San Juan Ixcoy': [
        ('', '53950627'),
    ],
}


# Retención de ISR sobre los intereses de ahorro (%). Confirmar con contabilidad.
ISR_INTERESES = 10

# WhatsApp de Atención al Cliente por agencia (8 dígitos). Mientras no se tenga el
# número de una agencia, se usa el WhatsApp general.
ATENCION_CLIENTE = {
    'Agencia Central': '51815595',
    'Agencia La Esperanza': '31371426',
    'Agencia Chimente': '39583326',
    'Agencia Totonicapán': '31808494',
    'Agencia San Rafael Pie de la Cuesta': '37607407',
    'Agencia La Concordia': '38660666',
    'Agencia San Pedro Soloma': '48930571',
    'Agencia San Juan Ixcoy': '53950808',
}


def atencion_por_agencia():
    out = []
    for a in AGENCIAS:
        wa = '502' + ATENCION_CLIENTE[a['nombre']] if a['nombre'] in ATENCION_CLIENTE else WHATSAPP
        out.append({'agencia': a['nombre'], 'wa': wa, 'tel': f'{wa[3:7]}-{wa[7:]}'})
    return out


def asesores_por_agencia():
    """Las 8 agencias con sus asesores."""
    out = []
    for a in AGENCIAS:
        gente = [{'nombre': n or 'Asesor de créditos', 'tel': f'{t[:4]}-{t[4:]}', 'wa': f'502{t}'}
                 for n, t in ASESORES.get(a['nombre'], [])]
        out.append({'agencia': a['nombre'], 'dir': a['dir'], 'asesores': gente})
    return out


RESPALDO = ['inacop', 'ingecop', 'fedecope', 'confecoac', 'sat']


def home(request):
    return render(request, 'core/home.html', {
        'page': 'home',
        'whatsapp': WHATSAPP,
        'hero_slides': HERO_SLIDES,
        'productos': PRODUCTOS,
        'requisitos': REQUISITOS,
        'beneficios': BENEFICIOS,
        'agencias': AGENCIAS,
        'respaldo': RESPALDO * 4,  # repetido: la mitad de la cinta debe ser más ancha que la pantalla
    })


# ---------- Créditos ----------
# Simulador: tasa anual de referencia (20%), cuota nivelada sobre saldo.
TASA_ANUAL_REF = 20
MONTO_MAX_CREDITO = 1_000_000
PLAZO_MAX_MESES = 120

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
    'Pagos extraordinarios a capital o intereses en cualquier momento',
    'Cancelación anticipada sin penalización',
    'Consultas, pagos y control desde FEDEAPP',
]

REQUISITOS_CREDITO = [
    {'icon': 'join', 'titulo': 'Ser asociado', 'desc': 'Asóciate con Q110.00 de aportación.'},
    {'icon': 'id', 'titulo': 'DPI vigente', 'desc': 'Documento personal de identificación.'},
    {'icon': 'doc', 'titulo': 'Recibo de servicio', 'desc': 'Luz, agua o teléfono.'},
]

# Garantías aceptadas (solo estas dos).
GARANTIAS_CREDITO = [
    {'icon': 'hipoteca', 'titulo': 'Garantía hipotecaria',
     'desc': 'Escritura de un terreno o inmueble como respaldo del crédito.'},
    {'icon': 'cert', 'titulo': 'Garantía sobre tus ahorros',
     'desc': 'Usa tus ahorros en la cooperativa como respaldo. Presenta tu certificado de ahorro.'},
]


def creditos(request):
    return render(request, 'core/creditos.html', {
        'page': 'creditos',
        'whatsapp': WHATSAPP,
        'lineas': LINEAS_CREDITO,
        'beneficios': BENEFICIOS_CREDITO,
        'requisitos': REQUISITOS_CREDITO,
        'garantias': GARANTIAS_CREDITO,
        'tasa_anual': TASA_ANUAL_REF,
        'monto_max': MONTO_MAX_CREDITO,
        'plazo_max': PLAZO_MAX_MESES,
        'asesores': asesores_por_agencia(),
    })


# Enlace de la app COPEBA en la tienda: vacío mientras no esté publicada (se muestra "Próximamente").
APP_COPEBA_URL = ''


def visa(request):
    nombres = [a['nombre'] for a in AGENCIAS]
    form = SolicitudTarjetaForm(request.POST or None, agencias=nombres)
    if request.method == 'POST' and form.is_valid():
        t = form.save()
        que = 'el cambio de tu tarjeta' if t.tipo == 'cambio' else 'tu nueva tarjeta'
        messages.success(request, f'¡Gracias, {t.nombre.split()[0]}! Recibimos tu solicitud para {que}. '
                                  f'Te avisaremos al {t.telefono[:4]}-{t.telefono[4:]} cuando puedas recogerla en {t.agencia}.')
        return redirect('/visa/#solicitar')
    return render(request, 'core/visa.html', {
        'page': 'visa', 'whatsapp': WHATSAPP, 'form': form, 'app_url': APP_COPEBA_URL,
    })


# ---------- Quiénes somos (fuente: copeba.com.gt/?page_id=1625) ----------
# Texto completo de la página original; solo se corrigió ortografía y puntuación.
HISTORIA = [
    {'eyebrow': '11 de septiembre de 1990', 'titulo': 'Conoce nuestra historia', 'img': 'core/img/qs-primera-tienda.jpg',
     'alt': 'Primera tienda de la cooperativa con vecinos de Barraneché', 'parrafos': [
        'Los fundadores se reunieron con el propósito de fundar una cooperativa en la comunidad, ya que en ese entonces no existía. Después de varias reuniones, los promotores de salud, junto con el estudiante practicante de medicina y el técnico de salud rural, se reunieron el 11 de septiembre con 27 vecinos de la comunidad para celebrar la primera asamblea general, y decidieron fundar una cooperativa de consumo diario básico.',
        'El 16 de octubre de 1990 se instaló la primera venta de artículos de consumo básico, con un capital de tres mil quetzales (Q3,000.00) aportado por los 35 socios fundadores de la cooperativa. Se instaló en la casa de la asociada Manuela María Aguilar Tumax, donde permaneció 5 años.',
    ]},
    {'eyebrow': '1991 – 1993', 'titulo': 'Registro de la cooperativa', 'img': 'core/img/qs-registro-36.jpg',
     'alt': "Actividad navideña frente a la Cooperativa Integral de Consumo Junelik K'aslik Tinimit", 'parrafos': [
        'El 25 de abril de 1991 se inscribió en el Registro del Instituto Nacional de Cooperativas (INACOP), en la Ciudad Capital, bajo el número 175, libro 1, folio 175 de Inscripción de Cooperativas de Consumo.',
        "El 6 de octubre de 1993 se compró un predio de terreno de una cuerda, con aportación adicional y préstamo de los asociados, donde se construyó la nueva sede central de la Cooperativa Integral de Ahorro y Crédito \"Junelik K'aslik Tinimit Barraneché\", R.L. (Pueblo siempre vivo), COPEBA, R.L.",
    ]},
    {'eyebrow': '1994 – 1995', 'titulo': 'Construcción de la cooperativa', 'img': 'core/img/qs-equipo-1994.jpg',
     'alt': 'Equipo de COPEBA frente a la sede', 'parrafos': [
        'El 28 de noviembre de 1994 se inició la construcción del primer local de la cooperativa, con la colaboración de la directiva, asociados activos y algunos vecinos voluntarios de la comunidad, con material de adobe y techo de lámina. Se inauguró el 28 de febrero de 1995.',
        'El 1 de junio de 1995 se trasladaron las ventas al nuevo local de la cooperativa.',
    ]},
    {'eyebrow': '1997 – 1998', 'titulo': 'Volver a empezar', 'img': 'core/img/qs-1997.jpg',
     'alt': 'Ceremonia de inicio de la construcción de COPEBA, R.L.', 'parrafos': [
        'El 29 de junio de 1997 un incendio consumió totalmente los bienes de la cooperativa; solo quedaron los inmuebles.',
        'Pocos días después, el 3 de julio, las ventas se reiniciaron con una sola caja de gaseosas, galletas y tortrix, gracias al esfuerzo de directivos, socios y vecinos. El 18 de enero de 1998, con mano de obra voluntaria, el local volvió a levantarse.',
    ]},
    {'eyebrow': '2013 – 2014', 'titulo': 'Cambio de actividad y nombre', 'img': 'core/img/qs-cambio-nombre.webp',
     'alt': 'Edificio de COPEBA, R.L.', 'parrafos': [
        'El 13 de agosto de 2013 se sentó la primera piedra para la construcción del nuevo edificio de la cooperativa, dando trabajo directo e indirecto a 10 socios de la cooperativa por más de un año, hasta culminar con su inauguración.',
        'El 30 de agosto de 2014 se realizó una asamblea general extraordinaria para tratar la reforma de los estatutos de la cooperativa. El motivo principal fue cambiar de actividad principal y de nombre: pasar de consumo diario a ahorro y crédito.',
        "El cambio de actividad y nombre se publicó en el diario oficial y en otro de mayor circulación del país el 3 de septiembre de 2014. El 10 de octubre de 2014 se aprobó la adopción de estatutos, y quedó oficialmente registrada en INACOP, en la Ciudad Capital, en el libro 01, folio No. 133, registro No. 193, con el nombre Cooperativa Integral de Ahorro y Crédito \"Junelik K'aslik Tinimit Barraneché\", Responsabilidad Limitada, que se identifica como COPEBA, R.L.",
    ]},
    {'eyebrow': '2021 – hoy', 'titulo': 'Más cerca de ti', 'img': 'core/img/qs-colaboradores.jpg',
     'alt': 'Equipo de colaboradores de COPEBA, R.L. frente a la agencia', 'parrafos': [
        'Desde 2021 hemos abierto nuevas agencias en La Esperanza, Chimente, Totonicapán, San Rafael Pie de la Cuesta (San Marcos), La Concordia y San Pedro Soloma (Huehuetenango), además de una ventanilla con horario extendido de lunes a domingo.',
        'Hoy celebramos 36 años al servicio de nuestros asociados y seguimos creciendo para llegar a más comunidades.',
    ]},
    {'eyebrow': 'Una nueva etapa', 'titulo': 'Nuevo edificio corporativo', 'img': 'core/img/qs-edificio-real.jpg',
     'alt': 'Nuevo edificio corporativo de COPEBA, R.L.', 'parrafos': [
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
    {'icon': 'piggy', 'nombre': 'Ahorro Corriente', 'dato': '3% anual', 'cta': 'Abrir cuenta', 'sim': 'corriente',
     'lista': ['Apertura desde Q25.00', 'Capitalizable trimestral', 'Retira cuando quieras en agencias',
               'Disponible con tu Tarjeta de Débito VISA']},
    {'icon': 'credit', 'nombre': 'Plazo Fijo', 'dato': 'Hasta 10% anual', 'cta': 'Ahorra ya', 'sim': 'fijo',
     'lista': ['Mínimo Q1,000.00', '3 meses: 7% anual', '6 meses: 8% anual', '1 año: 10% anual']},
    {'icon': 'coin', 'nombre': 'Ahorro Acumulativo', 'dato': 'Hasta 7.5% anual', 'cta': 'Empezar a ahorrar', 'sim': 'acumulativo',
     'lista': ['Mínimo Q1,000.00', 'Depósitos constantes cada mes', '6 meses: 6.5% anual', '1 año: 7.5% anual']},
    {'icon': 'users', 'nombre': 'Ahorro Infantil', 'dato': '3% anual', 'cta': 'Abrir cuenta infantil', 'sim': 'infantil',
     'lista': ['Apertura desde Q25.00', 'Capitalizable trimestral', 'A nombre del niño o niña',
               'Enseña el valor del ahorro desde pequeños']},
]

# Simulador de ahorro: tasas anuales (%) por plazo en meses. 'libre' = el plazo lo elige el asociado.
SIM_AHORRO = {
    'corriente':   {'nombre': 'Ahorro Corriente',   'minimo': 25,   'aporte': True,  'libre': True,  'tasas': {'0': 3}},
    'infantil':    {'nombre': 'Ahorro Infantil',    'minimo': 25,   'aporte': True,  'libre': True,  'tasas': {'0': 3}},
    'fijo':        {'nombre': 'Plazo Fijo',         'minimo': 1000, 'aporte': False, 'libre': False, 'tasas': {'3': 7, '6': 8, '12': 10}},
    'acumulativo': {'nombre': 'Ahorro Acumulativo', 'minimo': 1000, 'aporte': True,  'libre': False, 'tasas': {'6': 6.5, '12': 7.5}},
}

REQ_ADULTOS = ['DPI', 'Recibo de luz, agua o teléfono', 'Aportación de Q110.00', 'Ahorro corriente de Q25.00']
REQ_NINOS = ['DPI del encargado', 'Recibo de luz, agua o teléfono', 'Certificado de nacimiento',
             'Aportación de Q30.00', 'Ahorro infantil de Q25.00']


# (imagen en core/img/, texto de la imagen para lectores de pantalla)
# Beneficios: se muestran como tarjetas (icono, título y descripción), sin imágenes.
BEN = {
    'premios':    {'icon': 'gift',     'titulo': 'Premios al instante',
                   'desc': 'Al aperturar o incrementar tus ahorros recibes un regalo al instante.'},
    'seguro':     {'icon': 'salud',    'titulo': 'Enfermedades terminales',
                   'desc': 'Adelanto del 35% del seguro de vida gratuito.'},
    'ahorros':    {'icon': 'piggy',    'titulo': 'Ahorros',
                   'desc': 'Las mejores tasas de interés a nivel nacional.'},
    'vida':       {'icon': 'heart',    'titulo': 'Seguro de vida gratis',
                   'desc': 'Por muerte natural, de Q10,000.00.'},
    'estados':    {'icon': 'doc',      'titulo': 'Estados de cuenta',
                   'desc': 'Consulta de estados de cuenta en el momento que se necesite.'},
    'asambleas':  {'icon': 'users',    'titulo': 'Participación en asambleas',
                   'desc': 'Voz y voto de cada asociado en las decisiones de la cooperativa.'},
    'mobiliario': {'icon': 'toldo',    'titulo': 'Mobiliario',
                   'desc': 'Uso de toldos, escenarios, vehículos, carrileras e inflables, sujeto a disponibilidad de la agencia.'},
    'prestamos':  {'icon': 'credit',   'titulo': 'Acceso a préstamos',
                   'desc': 'Acceso a las líneas de crédito para hacer realidad cada proyecto.'},
    'sorteos':    {'icon': 'ticket',   'titulo': 'Participación en sorteos',
                   'desc': 'Participación en todos los sorteos vigentes.'},
}
BEN_AHORRO = [BEN[k] for k in ('premios', 'seguro', 'ahorros', 'vida')]
BEN_ASOCIARTE = [BEN[k] for k in ('estados', 'asambleas', 'mobiliario', 'prestamos', 'sorteos')]
BENEFICIOS = [BEN[k] for k in ('ahorros', 'seguro', 'premios', 'vida', 'prestamos', 'estados', 'sorteos', 'asambleas', 'mobiliario')]


def ahorro(request):
    return render(request, 'core/ahorro.html', {
        'page': 'ahorro', 'whatsapp': WHATSAPP, 'cuentas': CUENTAS_AHORRO, 'ahorros': AHORROS,
        'req_adultos': REQ_ADULTOS, 'req_ninos': REQ_NINOS, 'sim_ahorro': SIM_AHORRO,
        'isr': ISR_INTERESES, 'atencion': atencion_por_agencia(),
        # duplicados: el carrusel infinito necesita más tarjetas de las que se ven a la vez
        'ben_ahorro': BEN_AHORRO * 2, 'ben_asociarte': BEN_ASOCIARTE * 2,
        'asesores': asesores_por_agencia(),
    })


# ---------- Agencias ----------
# Si se agregan coordenadas exactas ('coords': 'lat,lng'), los mapas las usan en lugar de la búsqueda por texto.
COORDS = {
    1: '14.8250556,-91.2229444',
    3: '14.8246389,-91.2303611',
    4: '14.9480556,-91.2283333',
    5: '14.9115556,-91.3668333',
    6: '14.9319722,-91.9155833',
    7: '14.832722,-91.246428',
    8: '15.6563611,-91.4337222',
    9: '15.5980556,-91.4473611',
}


def agencias(request):
    from urllib.parse import quote
    items = []
    for a in AGENCIAS:
        dest = COORDS.get(a['n']) or f"Cooperativa COPEBA {a['dir']}, Guatemala"
        q = quote(dest)
        tel = ATENCION_CLIENTE.get(a['nombre'], WHATSAPP[3:])
        items.append({**a,
            'tel': f'{tel[:4]}-{tel[4:]}', 'wa': f'502{tel}',
            'gmaps': f'https://www.google.com/maps/dir/?api=1&destination={q}',
            'amaps': f'https://maps.apple.com/?daddr={q}',
            'embed': f'https://maps.google.com/maps?q={q}&z=15&output=embed',
        })
    return render(request, 'core/agencias.html', {'page': 'agencias', 'whatsapp': WHATSAPP, 'agencias': items})


# ---------- Asóciate ----------
from django.contrib import messages
from django.shortcuts import redirect
from .forms import PreafiliacionForm, SolicitudTarjetaForm


def asociate(request):
    nombres = [a['nombre'] for a in AGENCIAS]
    form = PreafiliacionForm(request.POST or None, agencias=nombres)
    if request.method == 'POST' and form.is_valid():
        p = form.save()
        messages.success(request, f'¡Gracias, {p.nombre.split()[0]}! Recibimos tu solicitud. Te contactaremos al {p.telefono[:4]}-{p.telefono[4:]} para agendar tu cita en {p.agencia}.')
        return redirect('asociate')
    return render(request, 'core/asociate.html', {
        'page': 'asociate', 'whatsapp': WHATSAPP, 'form': form, 'requisitos': REQUISITOS,
    })
