import streamlit as st

# ── Configuración de página ──────────────────────────────────────────────────
st.set_page_config(
    page_title="TecnoIA – Tecnología con Inteligencia",
    page_icon="💡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── CSS global ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;700;800&family=DM+Mono:wght@300;400;500&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: #0a0a0f;
    color: #e8e8f0;
}

/* Fondo cuadriculado */
.stApp {
    background-color: #0a0a0f;
    background-image:
        linear-gradient(rgba(0,229,255,0.03) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0,229,255,0.03) 1px, transparent 1px);
    background-size: 60px 60px;
}

/* Ocultar header y footer de Streamlit */
#MainMenu, header, footer { visibility: hidden; }
.block-container { padding-top: 0 !important; max-width: 1200px; }

/* Tipografía base */
h1, h2, h3 { font-family: 'Syne', sans-serif; letter-spacing: -0.03em; }

/* ── NAV ── */
.nav-bar {
    display: flex; align-items: center; justify-content: space-between;
    padding: 20px 60px;
    background: rgba(10,10,15,0.92);
    border-bottom: 1px solid rgba(0,229,255,0.12);
    position: sticky; top: 0; z-index: 999;
    backdrop-filter: blur(20px);
    margin-bottom: 0;
}
.nav-logo { font-family:'Syne',sans-serif; font-weight:800; font-size:1.5rem; color:#e8e8f0; }
.nav-logo span { color:#00e5ff; }
.nav-links { display:flex; gap:32px; list-style:none; padding:0; margin:0; }
.nav-links a { font-family:'DM Mono',monospace; font-size:0.75rem; letter-spacing:0.1em;
               text-transform:uppercase; color:#7070a0; text-decoration:none; }
.nav-links a:hover { color:#00e5ff; }
.nav-cta {
    font-family:'DM Mono',monospace; font-size:0.75rem; letter-spacing:0.1em;
    text-transform:uppercase; padding:10px 22px;
    border:1px solid #00e5ff; color:#00e5ff; background:transparent;
    text-decoration:none; transition:all .3s;
}
.nav-cta:hover { background:#00e5ff; color:#0a0a0f; }

/* ── HERO ── */
.hero {
    min-height: 88vh;
    padding: 100px 60px 80px;
    display: flex; flex-direction: column; justify-content: center;
    position: relative; overflow: hidden;
}
.hero-badge {
    display: inline-flex; align-items: center; gap: 8px;
    font-family:'DM Mono',monospace; font-size:.72rem; letter-spacing:.15em;
    text-transform:uppercase; color:#00e5ff;
    border:1px solid rgba(0,229,255,.2); padding:8px 16px;
    background:rgba(0,229,255,.04); margin-bottom:28px; width:fit-content;
}
.badge-dot {
    width:6px; height:6px; border-radius:50%; background:#00e5ff;
    display:inline-block;
    animation: blink 2s infinite;
}
@keyframes blink { 0%,100%{opacity:1} 50%{opacity:.3} }

.hero-title {
    font-family:'Syne',sans-serif; font-weight:800;
    font-size:clamp(3rem,8vw,6.5rem); line-height:.95;
    letter-spacing:-.04em; margin-bottom:24px;
}
.hero-title .outline {
    -webkit-text-stroke:1px #00e5ff; color:transparent;
}
.hero-desc {
    font-size:1.05rem; line-height:1.7; color:#7070a0;
    max-width:520px; margin-bottom:40px;
}
.hero-btn-row { display:flex; gap:16px; flex-wrap:wrap; margin-bottom:60px; }
.btn-primary {
    font-family:'DM Mono',monospace; font-size:.82rem; letter-spacing:.1em;
    text-transform:uppercase; padding:14px 32px;
    background:#00e5ff; color:#0a0a0f; text-decoration:none; font-weight:500;
    display:inline-block; transition:all .3s;
}
.btn-primary:hover { background:#00c8e0; }
.btn-outline {
    font-family:'DM Mono',monospace; font-size:.82rem; letter-spacing:.1em;
    text-transform:uppercase; padding:14px 32px;
    background:transparent; color:#e8e8f0;
    border:1px solid rgba(255,255,255,.15); text-decoration:none;
    display:inline-block; transition:all .3s;
}
.btn-outline:hover { border-color:#00e5ff; color:#00e5ff; }

/* Stats */
.hero-stats { display:flex; gap:48px; flex-wrap:wrap; }
.stat-num { font-family:'Syne',sans-serif; font-size:2.4rem; font-weight:800; color:#00e5ff; }
.stat-label { font-family:'DM Mono',monospace; font-size:.7rem; letter-spacing:.1em;
              text-transform:uppercase; color:#7070a0; }

/* ── SECTION COMMON ── */
.section-wrap { padding: 100px 60px; }
.section-wrap-alt { padding: 100px 60px; background: #0f0f1a; }
.section-tag {
    font-family:'DM Mono',monospace; font-size:.72rem; letter-spacing:.2em;
    text-transform:uppercase; color:#00e5ff; display:block; margin-bottom:12px;
}
.section-title {
    font-family:'Syne',sans-serif; font-weight:800;
    font-size:clamp(2rem,5vw,3.2rem); line-height:1.05; margin-bottom:56px;
}
.section-title em { font-style:normal; -webkit-text-stroke:1px #00e5ff; color:transparent; }

/* ── SERVICE CARDS ── */
.services-grid { display:grid; grid-template-columns:repeat(3,1fr); gap:2px; }
@media(max-width:900px){ .services-grid{grid-template-columns:1fr;} }

.service-card {
    background:#13131f; padding:40px 36px;
    border:1px solid transparent;
    position:relative; overflow:hidden;
    transition:all .3s;
}
.service-card:hover { background:#1a1a2e; border-color:rgba(0,229,255,.12); transform:translateY(-4px); }
.service-badge {
    display:inline-block; font-family:'DM Mono',monospace; font-size:.65rem;
    letter-spacing:.15em; text-transform:uppercase; padding:4px 10px;
    border:1px solid; margin-bottom:28px;
}
.badge-active   { border-color:rgba(0,229,255,.4);   color:#00e5ff; background:rgba(0,229,255,.06); }
.badge-retail   { border-color:rgba(124,58,237,.4);  color:#a78bfa; background:rgba(124,58,237,.06); }
.badge-soon     { border-color:rgba(245,158,11,.4);  color:#f59e0b; background:rgba(245,158,11,.06); }
.service-num { font-family:'Syne',sans-serif; font-size:4rem; font-weight:800;
               color:rgba(255,255,255,.04); position:absolute; top:12px; right:20px; }
.service-name { font-family:'Syne',sans-serif; font-size:1.5rem; font-weight:700;
                letter-spacing:-.02em; margin:16px 0 12px; }
.service-desc { font-size:.88rem; line-height:1.7; color:#7070a0; margin-bottom:24px; }
.service-items { list-style:none; padding:0; display:flex; flex-direction:column; gap:8px; }
.service-items li { font-family:'DM Mono',monospace; font-size:.76rem; color:#7070a0;
    display:flex; align-items:center; gap:10px;
    padding-bottom:8px; border-bottom:1px solid rgba(255,255,255,.04); }
.service-items li:last-child { border-bottom:none; }
.service-items li::before { content:''; width:4px; height:4px; border-radius:50%;
    background:#00e5ff; flex-shrink:0; }

/* ── PROCESS ── */
.process-item {
    display:grid; grid-template-columns:80px 1fr; gap:40px;
    padding:40px 0; border-bottom:1px solid rgba(0,229,255,.1); align-items:start;
}
.process-num { font-family:'Syne',sans-serif; font-size:3rem; font-weight:800;
               color:rgba(255,255,255,.08); }
.process-title { font-family:'Syne',sans-serif; font-size:1.3rem; font-weight:700;
                 letter-spacing:-.02em; margin-bottom:10px; }
.process-desc  { font-size:.9rem; line-height:1.7; color:#7070a0; }

/* ── PRODUCTS ── */
.products-grid { display:grid; grid-template-columns:repeat(auto-fill,minmax(200px,1fr)); gap:16px; }
.product-card {
    background:#13131f; padding:28px 24px;
    border:1px solid rgba(0,229,255,.1); position:relative; transition:all .3s;
}
.product-card:hover { transform:translateY(-6px); box-shadow:0 0 40px rgba(0,229,255,.12); }
.product-emoji { font-size:1.8rem; margin-bottom:16px; display:block; }
.product-name  { font-family:'Syne',sans-serif; font-size:1rem; font-weight:700; margin-bottom:6px; }
.product-cat   { font-family:'DM Mono',monospace; font-size:.68rem; letter-spacing:.1em;
                 text-transform:uppercase; color:#7070a0; }

/* ── CONTACT ── */
.contact-grid { display:grid; grid-template-columns:1fr 1fr; gap:72px; align-items:start; }
@media(max-width:900px){ .contact-grid{grid-template-columns:1fr;} }
.contact-tagline { font-size:.95rem; line-height:1.7; color:#7070a0; margin-bottom:40px; }
.contact-method {
    display:flex; align-items:center; gap:20px; padding:18px 22px;
    background:#13131f; border:1px solid rgba(0,229,255,.12);
    text-decoration:none; color:inherit; margin-bottom:12px; transition:border-color .3s;
}
.contact-method:hover { border-color:#00e5ff; }
.method-icon { font-size:1.2rem; width:40px; text-align:center; }
.method-label { font-family:'DM Mono',monospace; font-size:.68rem; letter-spacing:.1em;
                text-transform:uppercase; color:#7070a0; margin-bottom:3px; }
.method-value { font-size:.92rem; font-weight:500; }

/* ── FOOTER ── */
.footer-bar {
    padding:48px 60px; border-top:1px solid rgba(0,229,255,.1);
    display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:16px;
    background:#0a0a0f;
}
.footer-logo { font-family:'Syne',sans-serif; font-weight:800; font-size:1.3rem; }
.footer-logo span { color:#00e5ff; }
.footer-links { display:flex; gap:28px; }
.footer-links a { font-family:'DM Mono',monospace; font-size:.7rem; letter-spacing:.08em;
    text-transform:uppercase; color:#7070a0; text-decoration:none; }
.footer-links a:hover { color:#00e5ff; }
.footer-copy { font-family:'DM Mono',monospace; font-size:.7rem; letter-spacing:.06em; color:#7070a0; }
</style>
""", unsafe_allow_html=True)


# ── NAV ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="nav-bar">
  <div class="nav-logo">Tecno<span>IA</span></div>
  <ul class="nav-links">
    <li><a href="#servicios">Servicios</a></li>
    <li><a href="#proceso">Proceso</a></li>
    <li><a href="#productos">Productos</a></li>
    <li><a href="#contacto">Contacto</a></li>
  </ul>
  <a href="#contacto" class="nav-cta">Cotizar ahora</a>
</div>
""", unsafe_allow_html=True)


# ── HERO ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <div class="hero-badge"><span class="badge-dot"></span> Servicios tecnológicos en Rionegro</div>
  <h1 class="hero-title">
    Tecnología<br><span class="outline">inteligente</span>
  </h1>
  <p class="hero-desc">
    Soporte técnico, seguridad CCTV y componentes de calidad.
    Soluciones reales para hogares y empresas en Antioquia.
  </p>
  <div class="hero-btn-row">
    <a href="#servicios" class="btn-primary">Ver servicios</a>
    <a href="#contacto" class="btn-outline">Hablar con nosotros</a>
  </div>
  <div class="hero-stats">
    <div>
      <div class="stat-num">100%</div>
      <div class="stat-label">Garantía en servicio</div>
    </div>
    <div>
      <div class="stat-num">3</div>
      <div class="stat-label">Líneas de servicio</div>
    </div>
    <div>
      <div class="stat-num">24h</div>
      <div class="stat-label">Tiempo de respuesta</div>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)


# ── SERVICIOS ────────────────────────────────────────────────────────────────
st.markdown('<div id="servicios" class="section-wrap-alt">', unsafe_allow_html=True)
st.markdown("""
<span class="section-tag">// Lo que hacemos</span>
<h2 class="section-title">Nuestros<br><em>servicios</em></h2>
""", unsafe_allow_html=True)

st.markdown("""
<div class="services-grid">

  <div class="service-card">
    <span class="service-badge badge-active">● Disponible</span>
    <div class="service-num">01</div>
    <svg width="52" height="52" viewBox="0 0 56 56" fill="none" xmlns="http://www.w3.org/2000/svg">
      <rect x="8" y="12" width="40" height="26" rx="2" stroke="#00e5ff" stroke-width="1.5"/>
      <path d="M20 44h16M28 38v6" stroke="#00e5ff" stroke-width="1.5" stroke-linecap="square"/>
      <path d="M22 22l4 4-4 4M30 30h4" stroke="#00e5ff" stroke-width="1.5" stroke-linecap="square"/>
    </svg>
    <div class="service-name">Soporte<br>Técnico</div>
    <p class="service-desc">Mantenimiento preventivo y correctivo para tus equipos. Diagnóstico rápido, soluciones duraderas.</p>
    <ul class="service-items">
      <li>Mantenimiento preventivo y correctivo de PCs / Laptops</li>
      <li>Eliminación de virus y optimización de software</li>
      <li>Ensamble de equipos a la medida</li>
      <li>Activación de Windows y Office</li>
      <li>Recuperación de datos y formateo</li>
    </ul>
  </div>

  <div class="service-card">
    <span class="service-badge badge-retail">● Disponible</span>
    <div class="service-num">02</div>
    <svg width="52" height="52" viewBox="0 0 56 56" fill="none" xmlns="http://www.w3.org/2000/svg">
      <path d="M10 16h36l-4 18H14L10 16z" stroke="#a78bfa" stroke-width="1.5"/>
      <path d="M10 16l-2-8H4" stroke="#a78bfa" stroke-width="1.5" stroke-linecap="square"/>
      <circle cx="20" cy="42" r="3" stroke="#a78bfa" stroke-width="1.5"/>
      <circle cx="36" cy="42" r="3" stroke="#a78bfa" stroke-width="1.5"/>
    </svg>
    <div class="service-name">Comercio<br>Retail</div>
    <p class="service-desc">Componentes originales y kits de seguridad. Todo lo que necesitas para tu equipo o negocio.</p>
    <ul class="service-items">
      <li>SSD, RAM y almacenamiento</li>
      <li>Periféricos: teclados, mouses, headsets</li>
      <li>Fuentes de poder certificadas</li>
      <li>Kits de cámaras de seguridad</li>
      <li>Accesorios y cables</li>
    </ul>
  </div>

  <div class="service-card" style="opacity:.65;">
    <span class="service-badge badge-soon">◌ Próximamente</span>
    <div class="service-num">03</div>
    <svg width="52" height="52" viewBox="0 0 56 56" fill="none" xmlns="http://www.w3.org/2000/svg">
      <circle cx="28" cy="28" r="10" stroke="#f59e0b" stroke-width="1.5"/>
      <circle cx="28" cy="28" r="3" fill="#f59e0b"/>
      <path d="M28 10v6M28 40v6M10 28h6M40 28h6" stroke="#f59e0b" stroke-width="1.5" stroke-linecap="square"/>
    </svg>
    <div class="service-name">Seguridad<br>CCTV</div>
    <p class="service-desc">Sistemas de vigilancia profesionales. Diseño de cobertura, instalación y monitoreo remoto desde tu móvil.</p>
    <ul class="service-items">
      <li>Diseño de planos de cobertura</li>
      <li>Cableado UTP y Coaxial estructurado</li>
      <li>Configuración de DVR / NVR</li>
      <li>Visualización remota en móvil</li>
      <li>Mantenimiento y soporte técnico</li>
    </ul>
  </div>

</div>
""", unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)


# ── PROCESO ──────────────────────────────────────────────────────────────────
st.markdown('<div id="proceso" class="section-wrap">', unsafe_allow_html=True)
st.markdown("""
<span class="section-tag">// Cómo trabajamos</span>
<h2 class="section-title">Nuestro<br><em>proceso</em></h2>
""", unsafe_allow_html=True)

steps = [
    ("01", "Diagnóstico inicial",
     "Analizamos tu necesidad o equipo sin costo. Te explicamos el problema con claridad, sin tecnicismos innecesarios, para que tomes la mejor decisión."),
    ("02", "Cotización transparente",
     "Recibes una cotización detallada con precios claros antes de cualquier intervención. Sin sorpresas al final."),
    ("03", "Ejecución con garantía",
     "Trabajamos con repuestos originales y metodología verificada. Cada servicio incluye garantía escrita sobre el trabajo realizado."),
    ("04", "Seguimiento post-servicio",
     "Hacemos seguimiento después de la entrega. Si algo no funciona como se esperaba, regresamos sin costo adicional."),
]
for num, title, desc in steps:
    st.markdown(f"""
    <div class="process-item">
      <div class="process-num">{num}</div>
      <div>
        <div class="process-title">{title}</div>
        <div class="process-desc">{desc}</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)


# ── PRODUCTOS ────────────────────────────────────────────────────────────────
st.markdown('<div id="productos" class="section-wrap-alt">', unsafe_allow_html=True)
st.markdown("""
<span class="section-tag">// Lo que vendemos</span>
<h2 class="section-title">Componentes<br><em>& Equipos</em></h2>
""", unsafe_allow_html=True)

products = [
    ("💾", "SSD & Almacenamiento", "Hardware"),
    ("🧠", "Memoria RAM", "Hardware"),
    ("⌨️", "Teclados & Mouses", "Periféricos"),
    ("🔌", "Fuentes de Poder", "Hardware"),
    ("🎧", "Headsets & Audio", "Periféricos"),
    ("📷", "Kits de Cámaras", "Seguridad"),
    ("🖥️", "Monitores", "Periféricos"),
    ("🔧", "Cables & Accesorios", "Complementos"),
]
cards_html = '<div class="products-grid">'
for emoji, name, cat in products:
    cards_html += f"""
    <div class="product-card">
      <span class="product-emoji">{emoji}</span>
      <div class="product-name">{name}</div>
      <div class="product-cat">{cat}</div>
    </div>"""
cards_html += '</div>'
st.markdown(cards_html, unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)


# ── CONTACTO ─────────────────────────────────────────────────────────────────
st.markdown('<div id="contacto" class="section-wrap">', unsafe_allow_html=True)
st.markdown("""
<span class="section-tag">// Hablemos</span>
<h2 class="section-title">¿Listo para<br><em>empezar?</em></h2>
<p class="contact-tagline">Escríbenos, llámanos o visítanos. Estamos en Rionegro, Antioquia. Respondemos en menos de 24 horas.</p>
""", unsafe_allow_html=True)

col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.markdown("""
    <a href="https://wa.me/573000000000" class="contact-method">
      <div class="method-icon">💬</div>
      <div>
        <div class="method-label">WhatsApp</div>
        <div class="method-value">+57 300 000 0000</div>
      </div>
    </a>
    <a href="mailto:hola@tecnoia.com.co" class="contact-method">
      <div class="method-icon">✉️</div>
      <div>
        <div class="method-label">Email</div>
        <div class="method-value">hola@tecnoia.com.co</div>
      </div>
    </a>
    <div class="contact-method">
      <div class="method-icon">📍</div>
      <div>
        <div class="method-label">Ubicación</div>
        <div class="method-value">Rionegro, Antioquia</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    with st.form("contact_form"):
        c1, c2 = st.columns(2)
        with c1:
            nombre = st.text_input("Nombre", placeholder="Tu nombre")
        with c2:
            telefono = st.text_input("Teléfono", placeholder="+57 000 000 0000")

        servicio = st.selectbox("Servicio de interés", [
            "Selecciona una opción",
            "Soporte técnico",
            "Compra de componentes",
            "Sistema CCTV (próximamente)",
            "Otro",
        ])
        mensaje = st.text_area("Mensaje", placeholder="Cuéntanos qué necesitas...", height=130)

        submitted = st.form_submit_button("Enviar mensaje →")
        if submitted:
            if nombre and mensaje:
                st.success("¡Mensaje recibido! Te contactamos pronto.")
            else:
                st.warning("Por favor completa tu nombre y mensaje.")

st.markdown('</div>', unsafe_allow_html=True)


# ── FOOTER ───────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer-bar">
  <div class="footer-logo">Tecno<span>IA</span></div>
  <div class="footer-links">
    <a href="#servicios">Servicios</a>
    <a href="#productos">Productos</a>
    <a href="#contacto">Contacto</a>
  </div>
  <div class="footer-copy">© 2025 TecnoIA — Rionegro, Antioquia</div>
</div>
""", unsafe_allow_html=True)
