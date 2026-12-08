from base64 import b64encode
from pathlib import Path

import streamlit as st


PROJECT_ROOT = Path(__file__).resolve().parent
SUPPLIED_LOGO = PROJECT_ROOT / "assets" / "eee-logo.png"

st.set_page_config(
    page_title="Emergency Engineer Experts",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    .stApp {
        background:
            radial-gradient(ellipse at 82% 4%, rgba(32, 111, 158, 0.18), transparent 34%),
            #07111f;
    }
    .block-container {
        max-width: 1180px;
        padding-top: 2rem;
        padding-bottom: 4rem;
    }
    [data-testid="stSidebar"] {
        background: #0a1625;
        border-right: 1px solid rgba(151, 181, 207, 0.12);
    }
    .eyebrow {
        color: #58c4f5;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.16em;
        text-transform: uppercase;
    }
    .hero {
        padding: clamp(1.5rem, 5vw, 3.8rem);
        border: 1px solid rgba(160, 191, 217, 0.18);
        border-radius: 24px;
        background:
            linear-gradient(115deg, rgba(12, 31, 50, 0.97), rgba(11, 24, 40, 0.82)),
            #0c1f32;
        box-shadow: 0 24px 70px rgba(0, 0, 0, 0.2);
    }
    .hero-layout {
        display: grid;
        grid-template-areas: "copy emblem";
        grid-template-columns: minmax(0, 1fr) minmax(180px, 250px);
        align-items: center;
        gap: clamp(1.5rem, 4vw, 3.25rem);
    }
    .hero-copy-block {
        grid-area: copy;
    }
    .hero h1 {
        max-width: 760px;
        margin: 0.55rem 0 1rem;
        color: #f2f7fc;
        font-size: clamp(2.4rem, 6vw, 4.5rem);
        font-weight: 750;
        letter-spacing: -0.055em;
        line-height: 1.04;
    }
    .hero-copy {
        max-width: 690px;
        color: #b7c8d8;
        font-size: 1.1rem;
        line-height: 1.75;
    }
    .principles {
        margin-top: 1.4rem;
        color: #e6edf5;
        font-size: 0.86rem;
        font-weight: 650;
        line-height: 2;
        letter-spacing: 0.07em;
    }
    .brand-emblem {
        grid-area: emblem;
        position: relative;
        width: min(100%, 236px);
        aspect-ratio: 1;
        margin-inline: auto;
        perspective: 900px;
        filter: drop-shadow(0 18px 26px rgba(0, 0, 0, 0.42));
    }
    .emblem-shell {
        position: absolute;
        inset: 3%;
        border: 1px solid rgba(231, 241, 249, 0.48);
        border-radius: 50%;
        background:
            radial-gradient(circle at 30% 20%, rgba(255, 255, 255, 0.48), transparent 18%),
            radial-gradient(circle at 50% 45%, #263c4c 0 44%, #101e2b 68%, #344957 74%, #101923 82%);
        box-shadow:
            inset 0 3px 6px rgba(255, 255, 255, 0.34),
            inset 0 -12px 20px rgba(0, 0, 0, 0.72),
            0 0 0 5px rgba(88, 196, 245, 0.06),
            0 0 34px rgba(88, 196, 245, 0.17);
        transform: rotateX(13deg);
        transform-style: preserve-3d;
        transition: transform 650ms cubic-bezier(0.2, 0.75, 0.25, 1), filter 650ms ease;
    }
    .brand-emblem:hover .emblem-shell {
        filter: brightness(1.14);
        transform: rotateX(8deg) rotateY(-13deg) rotateZ(5deg) scale(1.035);
    }
    .emblem-rim {
        position: absolute;
        inset: 1%;
        border: 2px solid rgba(226, 236, 243, 0.76);
        border-radius: 50%;
        background: conic-gradient(
            from 20deg,
            #647a88,
            #e3e9ec 9%,
            #657984 18%,
            #263b49 29%,
            #d3b96f 34%,
            #667d8b 43%,
            #e8edef 54%,
            #617884 66%,
            #253947 78%,
            #d4bc7c 84%,
            #6d8491 92%,
            #647a88
        );
        box-shadow:
            inset 0 2px 3px rgba(255, 255, 255, 0.72),
            inset 0 -4px 8px rgba(0, 0, 0, 0.78),
            0 2px 5px rgba(0, 0, 0, 0.65);
        animation: emblem-turn 38s linear infinite;
        transform: translateZ(8px);
    }
    .emblem-rim::before {
        position: absolute;
        inset: 8px;
        border: 1px solid rgba(16, 29, 41, 0.9);
        border-radius: 50%;
        background: linear-gradient(145deg, #102334, #263d4d 45%, #111f2c);
        box-shadow:
            inset 0 2px 5px rgba(255, 255, 255, 0.3),
            0 0 0 1px rgba(225, 237, 245, 0.4);
        content: "";
    }
    .emblem-ticks {
        position: absolute;
        inset: 8%;
        border-radius: 50%;
        background: repeating-conic-gradient(
            from 0deg,
            rgba(218, 228, 234, 0.9) 0deg 1.3deg,
            transparent 1.3deg 15deg
        );
        -webkit-mask: radial-gradient(
            circle,
            transparent 0 76%,
            #000 77% 84%,
            transparent 85%
        );
        mask: radial-gradient(
            circle,
            transparent 0 76%,
            #000 77% 84%,
            transparent 85%
        );
        opacity: 0.74;
        transform: translateZ(12px);
    }
    .emblem-core {
        position: absolute;
        inset: 24%;
        display: grid;
        place-items: center;
        border: 1px solid rgba(237, 244, 247, 0.7);
        border-radius: 50%;
        background:
            radial-gradient(circle at 34% 25%, rgba(255, 255, 255, 0.2), transparent 30%),
            linear-gradient(145deg, #415560, #192b38 48%, #0d1822);
        box-shadow:
            inset 0 2px 4px rgba(255, 255, 255, 0.3),
            inset 0 -8px 12px rgba(0, 0, 0, 0.7),
            0 0 0 4px rgba(11, 24, 35, 0.7);
        transform: translateZ(18px);
    }
    .emblem-monogram {
        color: #e7edf0;
        font-size: clamp(1.2rem, 3vw, 1.65rem);
        font-weight: 850;
        letter-spacing: 0.065em;
        line-height: 1;
        text-shadow:
            0 1px 0 #9eabb0,
            0 2px 0 #64747b,
            0 3px 0 #40535c,
            0 5px 9px rgba(0, 0, 0, 0.8);
    }
    .emblem-hub {
        position: absolute;
        top: 50%;
        left: 50%;
        width: 9px;
        aspect-ratio: 1;
        border: 1px solid rgba(255, 246, 209, 0.85);
        border-radius: 50%;
        background: radial-gradient(circle at 35% 30%, #fff4bf, #c5a95e 56%, #55451e);
        box-shadow: 0 0 12px rgba(220, 188, 108, 0.56);
        transform: translate(-50%, -50%) translateZ(24px);
    }
    .supplied-logo {
        display: block;
        width: 100%;
        height: 100%;
        object-fit: contain;
        border: 1px solid rgba(226, 236, 243, 0.32);
        border-radius: 18px;
        background: #e8e4da;
        filter: drop-shadow(0 15px 25px rgba(0, 0, 0, 0.45));
        transition: transform 500ms ease, filter 500ms ease;
    }
    .brand-emblem:hover .supplied-logo {
        filter: drop-shadow(0 18px 30px rgba(88, 196, 245, 0.28));
        transform: translateY(-4px) scale(1.03);
    }
    @keyframes emblem-turn {
        from { transform: translateZ(8px) rotate(0deg); }
        to { transform: translateZ(8px) rotate(360deg); }
    }
    .section-label {
        margin: 2.8rem 0 0.25rem;
        color: #58c4f5;
        font-size: 0.76rem;
        font-weight: 700;
        letter-spacing: 0.15em;
        text-transform: uppercase;
    }
    .section-heading {
        margin: 0 0 0.45rem;
        color: #f2f7fc;
        font-size: clamp(1.6rem, 3vw, 2.1rem);
        font-weight: 700;
        letter-spacing: -0.035em;
    }
    .section-copy {
        margin-bottom: 1.2rem;
        color: #aebfd0;
        line-height: 1.65;
    }
    .domain-card {
        min-height: 190px;
        padding: 1.35rem;
        border: 1px solid rgba(160, 191, 217, 0.15);
        border-radius: 16px;
        background: linear-gradient(145deg, #10243a, #0b1929);
    }
    .domain-icon {
        font-size: 1.5rem;
    }
    .domain-card h3 {
        margin: 0.8rem 0 0.45rem;
        color: #edf4fa;
        font-size: 1.05rem;
    }
    .domain-card p {
        margin: 0;
        color: #aebfd0;
        font-size: 0.92rem;
        line-height: 1.6;
    }
    .domain-card {
        transition: transform 180ms ease, border-color 180ms ease, background 180ms ease;
    }
    .domain-card:hover {
        transform: translateY(-4px);
        border-color: rgba(88, 196, 245, 0.38);
        background: linear-gradient(145deg, #15304a, #0d1d2f);
    }
    .safety-note {
        margin: 1.2rem 0 0.8rem;
        padding: 0.85rem 1rem;
        border: 1px solid rgba(233, 188, 91, 0.28);
        border-left: 4px solid #e9bc5b;
        border-radius: 10px;
        background: rgba(233, 188, 91, 0.08);
        color: #d9cda9;
        font-size: 0.88rem;
        line-height: 1.55;
    }
    .path-card {
        height: 100%;
        padding: 1.1rem;
        border: 1px solid rgba(160, 191, 217, 0.14);
        border-radius: 14px;
        background: rgba(11, 25, 41, 0.72);
    }
    .path-card strong {
        display: block;
        margin-bottom: 0.45rem;
        color: #edf4fa;
    }
    .path-card span {
        color: #aebfd0;
        font-size: 0.9rem;
        line-height: 1.55;
    }
    [data-testid="stTextInput"] input {
        background: #0b1928;
        border-color: rgba(160, 191, 217, 0.22);
        color: #edf4fa;
    }
    [data-testid="stExpander"] {
        border: 1px solid rgba(160, 191, 217, 0.14);
        border-radius: 12px;
        background: #0b1928;
    }
    footer {
        margin-top: 3rem;
        padding-top: 1rem;
        border-top: 1px solid rgba(160, 191, 217, 0.12);
        color: #8195a8;
        font-size: 0.82rem;
    }
    @media (max-width: 640px) {
        .block-container {
            padding-top: 1rem;
        }
        .hero {
            border-radius: 16px;
        }
        .hero-layout {
            grid-template-areas:
                "emblem"
                "copy";
            grid-template-columns: minmax(0, 1fr);
        }
        .brand-emblem {
            width: min(58vw, 190px);
        }
    }
    @media (prefers-reduced-motion: reduce) {
        .emblem-rim {
            animation: none;
        }
        .emblem-shell,
        .supplied-logo {
            transition: none;
        }
        .brand-emblem:hover .emblem-shell {
            transform: rotateX(13deg);
        }
        .brand-emblem:hover .supplied-logo {
            transform: none;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.markdown("## EEE")
    st.caption("Emergency Engineer Experts")
    st.divider()
    st.markdown("**Portal areas**")
    st.markdown(
        '<a href="#learn" style="color:#58c4f5;text-decoration:none;">Learning disciplines</a><br>'
        '<a href="#paths" style="color:#58c4f5;text-decoration:none;">Learning paths</a>',
        unsafe_allow_html=True,
    )
    st.divider()
    st.caption("Life safety first")
    st.caption("For immediate danger, contact local emergency services.")

if SUPPLIED_LOGO.is_file():
    supplied_logo = b64encode(SUPPLIED_LOGO.read_bytes()).decode("ascii")
    emblem_markup = (
        '<img class="supplied-logo" '
        'src="data:image/png;base64,' + supplied_logo + '" '
        'alt="Emergency Engineer Experts logo">'
    )
else:
    emblem_markup = (
        '<div class="emblem-shell">'
        '<div class="emblem-rim"></div>'
        '<div class="emblem-ticks"></div>'
        '<div class="emblem-core">'
        '<span class="emblem-monogram">EEE</span>'
        '<span class="emblem-hub"></span>'
        '</div></div>'
    )

st.markdown(
    f"""
    <section class="hero">
        <div class="hero-layout">
            <div class="hero-copy-block">
                <div class="eyebrow">Engineering · Preparedness · Learning</div>
                <h1>Knowledge for a safer, more capable world.</h1>
                <div class="hero-copy">
                    Discover practical engineering knowledge, emergency preparedness, and
                    emerging technologies—organized to help curious minds learn, solve
                    problems, and serve their communities.
                </div>
                <div class="principles">
                    OBSERVE CAREFULLY. &nbsp; THINK LOGICALLY. &nbsp; PLAN REALISTICALLY.<br>
                    ACT RESPONSIBLY. &nbsp; LEARN CONTINUOUSLY.
                </div>
            </div>
            <div class="brand-emblem" role="img" aria-label="Emergency Engineer Experts logo">
                {emblem_markup}
            </div>
        </div>
    </section>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div id="learn" class="section-label">Explore the disciplines</div>
    <h2 class="section-heading">Engineering that serves people</h2>
    <div class="section-copy">
        A starting point for practical knowledge across connected fields.
    </div>
    """,
    unsafe_allow_html=True,
)

domains = [
    (
        "🦾",
        "Mechatronics & automation",
        "Explore the intersection of mechanical systems, electronics, and intelligent control.",
        ["mechanical", "electronics", "control", "robotics"],
    ),
    (
        "🚑",
        "Emergency engineering",
        "Learn how engineering principles support preparedness, response, and resilient systems.",
        ["safety", "preparedness", "response", "infrastructure"],
    ),
    (
        "🧠",
        "AI & software",
        "Discover software and emerging technologies that help solve real-world challenges.",
        ["software", "data", "artificial intelligence", "technology"],
    ),
]

query = st.text_input(
    "Search disciplines",
    placeholder="Try “safety”, “robotics”, or “software”",
    help="Filter the learning areas on this page.",
)
normalized_query = query.strip().lower()
filtered_domains = [
    domain
    for domain in domains
    if not normalized_query
    or normalized_query in " ".join((domain[1], domain[2], *domain[3])).lower()
]

if not filtered_domains:
    st.info("No disciplines match that search yet. Try a broader topic.")

columns = st.columns(3, gap="medium")
for column, (icon, title, description, _) in zip(columns, filtered_domains):
    with column:
        st.markdown(
            f"""
            <article class="domain-card">
                <div class="domain-icon">{icon}</div>
                <h3>{title}</h3>
                <p>{description}</p>
            </article>
            """,
            unsafe_allow_html=True,
        )

st.markdown(
    """
    <div class="safety-note">
        <strong>Safety reminder:</strong> Learning resources do not replace professional
        guidance, local protocols, or emergency services. If danger is immediate,
        stop and contact the appropriate emergency service.
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div id="paths" class="section-label">Start with a clear goal</div>
    <h2 class="section-heading">Suggested learning paths</h2>
    """,
    unsafe_allow_html=True,
)

learning_paths = [
    (
        "1 · Build preparedness",
        "Understand hazards, emergency plans, communications, and personal readiness.",
    ),
    (
        "2 · Understand systems",
        "Study how mechanical, electrical, software, and human systems interact.",
    ),
    (
        "3 · Apply responsibly",
        "Use checklists, testing, peer review, and professional standards before action.",
    ),
]

path_columns = st.columns(3, gap="medium")
for column, (title, description) in zip(path_columns, learning_paths):
    with column:
        st.markdown(
            f"""
            <div class="path-card">
                <strong>{title}</strong>
                <span>{description}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

with st.expander("Personal emergency preparation checklist"):
    st.checkbox("Know local emergency numbers", key="check_emergency_numbers")
    st.checkbox("Keep an emergency contact card", key="check_contact_card")
    st.checkbox("Prepare a basic household kit", key="check_household_kit")
    st.checkbox("Review evacuation routes", key="check_evacuation")
    st.caption(
        "Checklist items are general readiness prompts, not a substitute for "
        "official local guidance."
    )

st.markdown(
    f"""
    <footer>
        Emergency Engineer Experts · Responsible learning for practical engineering · {__import__("datetime").datetime.now().year}
    </footer>
    """,
    unsafe_allow_html=True,
)
