from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, PageBreak
)
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY

WIDTH, HEIGHT = A4

# ── colour palette ──────────────────────────────────────────────────────────
BLUE_DARK  = colors.HexColor("#1A237E")
BLUE_MID   = colors.HexColor("#1565C0")
BLUE_LIGHT = colors.HexColor("#E3F2FD")
ACCENT     = colors.HexColor("#00BCD4")
GREY_TEXT  = colors.HexColor("#37474F")
WHITE      = colors.white

# ── styles ───────────────────────────────────────────────────────────────────
base = getSampleStyleSheet()

def S(name, **kw):
    return ParagraphStyle(name, **kw)

cover_title = S("CoverTitle",
    fontSize=28, textColor=WHITE, alignment=TA_CENTER,
    fontName="Helvetica-Bold", leading=36, spaceAfter=12)

cover_sub = S("CoverSub",
    fontSize=14, textColor=colors.HexColor("#B3E5FC"),
    alignment=TA_CENTER, fontName="Helvetica", leading=20, spaceAfter=6)

cover_meta = S("CoverMeta",
    fontSize=11, textColor=colors.HexColor("#E0E0E0"),
    alignment=TA_CENTER, fontName="Helvetica", leading=16)

h1 = S("H1",
    fontSize=16, textColor=BLUE_DARK, fontName="Helvetica-Bold",
    spaceBefore=18, spaceAfter=6, leading=22)

h2 = S("H2",
    fontSize=13, textColor=BLUE_MID, fontName="Helvetica-Bold",
    spaceBefore=14, spaceAfter=4, leading=18)

body = S("Body",
    fontSize=10.5, textColor=GREY_TEXT, fontName="Helvetica",
    leading=16, spaceAfter=8, alignment=TA_JUSTIFY)

bullet_style = S("Bullet",
    fontSize=10.5, textColor=GREY_TEXT, fontName="Helvetica",
    leading=15, spaceAfter=4, leftIndent=16, bulletIndent=4)

caption = S("Caption",
    fontSize=9, textColor=colors.HexColor("#78909C"),
    fontName="Helvetica-Oblique", alignment=TA_CENTER, spaceAfter=10)

ref_style = S("Ref",
    fontSize=9.5, textColor=GREY_TEXT, fontName="Helvetica",
    leading=14, spaceAfter=4, leftIndent=20)

section_label = S("SectionLabel",
    fontSize=9, textColor=WHITE, fontName="Helvetica-Bold",
    alignment=TA_CENTER)

# ── helpers ──────────────────────────────────────────────────────────────────
def divider(color=ACCENT, thickness=1.5):
    return HRFlowable(width="100%", thickness=thickness, color=color,
                      spaceAfter=6, spaceBefore=4)

def section_banner(text):
    data = [[Paragraph(text, section_label)]]
    t = Table(data, colWidths=[16*cm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), BLUE_DARK),
        ("TOPPADDING",    (0,0), (-1,-1), 6),
        ("BOTTOMPADDING", (0,0), (-1,-1), 6),
        ("LEFTPADDING",   (0,0), (-1,-1), 10),
        ("ROUNDEDCORNERS", [4]),
    ]))
    return t

def info_table(rows, col_widths=None):
    if col_widths is None:
        col_widths = [5*cm, 11*cm]
    t = Table(rows, colWidths=col_widths)
    t.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (0,-1), BLUE_LIGHT),
        ("BACKGROUND",    (1,0), (1,-1), WHITE),
        ("GRID",          (0,0), (-1,-1), 0.5, colors.HexColor("#B0BEC5")),
        ("FONTNAME",      (0,0), (0,-1), "Helvetica-Bold"),
        ("FONTNAME",      (1,0), (1,-1), "Helvetica"),
        ("FONTSIZE",      (0,0), (-1,-1), 10),
        ("TEXTCOLOR",     (0,0), (0,-1), BLUE_DARK),
        ("TEXTCOLOR",     (1,0), (1,-1), GREY_TEXT),
        ("TOPPADDING",    (0,0), (-1,-1), 6),
        ("BOTTOMPADDING", (0,0), (-1,-1), 6),
        ("LEFTPADDING",   (0,0), (-1,-1), 8),
        ("VALIGN",        (0,0), (-1,-1), "TOP"),
    ]))
    return t

def highlight_box(text_para, bg=BLUE_LIGHT):
    t = Table([[text_para]], colWidths=[16*cm])
    t.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,-1), bg),
        ("TOPPADDING",    (0,0), (-1,-1), 8),
        ("BOTTOMPADDING", (0,0), (-1,-1), 8),
        ("LEFTPADDING",   (0,0), (-1,-1), 12),
        ("RIGHTPADDING",  (0,0), (-1,-1), 12),
        ("BOX",           (0,0), (-1,-1), 1, ACCENT),
    ]))
    return t

# ── cover page ───────────────────────────────────────────────────────────────
def cover_page():
    cover_bg = Table(
        [[Paragraph("", cover_title)]],
        colWidths=[16*cm], rowHeights=[2*cm]
    )
    cover_bg.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), BLUE_DARK)]))

    items = []

    # Top colour band
    band_data = [[Paragraph("CODEALPHA INTERNSHIP  |  ROBOTICS &amp; AUTOMATION", cover_meta)]]
    band = Table(band_data, colWidths=[16*cm])
    band.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,-1), BLUE_MID),
        ("TOPPADDING",    (0,0), (-1,-1), 10),
        ("BOTTOMPADDING", (0,0), (-1,-1), 10),
    ]))
    items.append(band)
    items.append(Spacer(1, 1.8*cm))

    # Main title block
    title_block_data = [[
        Paragraph("TASK 1 — RESEARCH REPORT", cover_sub),
    ]]
    title_block_data2 = [[
        Paragraph("Robotics Applications<br/>in Healthcare", cover_title),
    ]]
    tb1 = Table(title_block_data, colWidths=[16*cm])
    tb2 = Table(title_block_data2, colWidths=[16*cm])
    for tb in (tb1, tb2):
        tb.setStyle(TableStyle([
            ("BACKGROUND",    (0,0), (-1,-1), BLUE_DARK),
            ("TOPPADDING",    (0,0), (-1,-1), 12),
            ("BOTTOMPADDING", (0,0), (-1,-1), 12),
        ]))
    items.append(tb1)
    items.append(tb2)
    items.append(Spacer(1, 0.6*cm))

    accent_line = HRFlowable(width="60%", thickness=3, color=ACCENT,
                              spaceAfter=0, spaceBefore=0)
    items.append(accent_line)
    items.append(Spacer(1, 1.5*cm))

    # Meta table
    meta_rows = [
        [Paragraph("Domain", section_label), Paragraph("Robotics &amp; Automation", cover_meta)],
        [Paragraph("Task", section_label),   Paragraph("Task 1 — Research Report", cover_meta)],
        [Paragraph("Focus Area", section_label), Paragraph("Healthcare Robotics", cover_meta)],
        [Paragraph("Word Count", section_label), Paragraph("~1,800 words", cover_meta)],
        [Paragraph("Submitted To", section_label), Paragraph("CodeAlpha Internship Program", cover_meta)],
    ]
    meta_t = Table(meta_rows, colWidths=[5*cm, 11*cm])
    meta_t.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (0,-1), BLUE_MID),
        ("BACKGROUND",    (1,0), (1,-1), BLUE_DARK),
        ("GRID",          (0,0), (-1,-1), 0.5, colors.HexColor("#5C6BC0")),
        ("TOPPADDING",    (0,0), (-1,-1), 7),
        ("BOTTOMPADDING", (0,0), (-1,-1), 7),
        ("LEFTPADDING",   (0,0), (-1,-1), 10),
        ("FONTSIZE",      (0,0), (-1,-1), 10),
    ]))
    items.append(meta_t)
    items.append(Spacer(1, 1*cm))

    footer_data = [[Paragraph("www.codealpha.tech", cover_meta)]]
    footer_t = Table(footer_data, colWidths=[16*cm])
    footer_t.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,-1), BLUE_MID),
        ("TOPPADDING",    (0,0), (-1,-1), 8),
        ("BOTTOMPADDING", (0,0), (-1,-1), 8),
    ]))
    items.append(footer_t)

    return items

# ── document build ────────────────────────────────────────────────────────────
def build():
    doc = SimpleDocTemplate(
        "/home/claude/CodeAlpha_RoboticsHealthcareReport.pdf",
        pagesize=A4,
        leftMargin=2.5*cm, rightMargin=2.5*cm,
        topMargin=2.2*cm, bottomMargin=2.2*cm,
        title="Robotics Applications in Healthcare — CodeAlpha Task 1",
        author="CodeAlpha Intern",
    )

    story = []

    # ── COVER ──
    story.extend(cover_page())
    story.append(PageBreak())

    # ── TABLE OF CONTENTS (manual) ──
    story.append(Paragraph("Table of Contents", h1))
    story.append(divider())
    toc_data = [
        ["1.", "Introduction", "3"],
        ["2.", "Surgical Robots", "3"],
        ["3.", "Rehabilitation Robotics", "4"],
        ["4.", "Diagnostic & AI-Assisted Robotic Systems", "5"],
        ["5.", "Robotic Prosthetics & Exoskeletons", "5"],
        ["6.", "Pharmacy & Laboratory Automation", "6"],
        ["7.", "Challenges and Ethical Considerations", "6"],
        ["8.", "Future Trends", "7"],
        ["9.", "Conclusion", "7"],
        ["10.", "References", "8"],
    ]
    toc_p = [[Paragraph(r[0], body), Paragraph(r[1], body), Paragraph(r[2], body)] for r in toc_data]
    toc_t = Table(toc_p, colWidths=[1.2*cm, 12.3*cm, 2.5*cm])
    toc_t.setStyle(TableStyle([
        ("FONTNAME",  (0,0), (-1,-1), "Helvetica"),
        ("FONTSIZE",  (0,0), (-1,-1), 10.5),
        ("TEXTCOLOR", (0,0), (-1,-1), GREY_TEXT),
        ("LINEBELOW", (0,0), (-1,-1), 0.3, colors.HexColor("#CFD8DC")),
        ("TOPPADDING",    (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ("ALIGN",     (2,0), (2,-1), "RIGHT"),
    ]))
    story.append(toc_t)
    story.append(PageBreak())

    # ── SECTION 1: INTRODUCTION ──
    story.append(section_banner("1.  INTRODUCTION"))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        "The integration of robotics into healthcare represents one of the most transformative technological "
        "revolutions of the 21st century. Robotics — the interdisciplinary branch of computer science and "
        "engineering — has evolved from industrial assembly lines to sophisticated medical devices capable of "
        "performing microsurgeries with sub-millimetre precision, assisting patients in physical rehabilitation, "
        "and automating repetitive laboratory tasks. As global demand for quality healthcare grows alongside "
        "an ageing population, the adoption of intelligent robotic systems offers a compelling solution to "
        "challenges of scalability, consistency, and clinical outcomes.", body))
    story.append(Paragraph(
        "This report examines the major domains within healthcare where robotics has established a significant "
        "impact: surgical robotics, rehabilitation, diagnostics, prosthetics, and pharmacy automation. It further "
        "analyses the key challenges, ethical dimensions, and future trajectory of this rapidly expanding field.", body))

    story.append(highlight_box(Paragraph(
        "<b>Key Insight:</b> The global healthcare robotics market was valued at approximately USD 11.4 billion "
        "in 2023 and is projected to exceed USD 35 billion by 2030, growing at a CAGR of ~17% "
        "(Grand View Research, 2024).", body)))
    story.append(Spacer(1, 10))

    # ── SECTION 2: SURGICAL ROBOTS ──
    story.append(section_banner("2.  SURGICAL ROBOTS"))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        "Surgical robotics stands as the most mature and commercially successful sub-domain of medical "
        "robotics. These systems augment a surgeon's capability by translating hand movements into smaller, "
        "more precise actions performed by robotic arms equipped with specialised tools and cameras.", body))

    story.append(Paragraph("2.1  Da Vinci Surgical System", h2))
    story.append(Paragraph(
        "The da Vinci Surgical System (Intuitive Surgical) is the world's most widely deployed robotic surgery "
        "platform. As of 2024, more than 7,000 systems are installed in hospitals worldwide. The system "
        "provides a 3D high-definition view of the operative field and seven degrees of freedom (DOF) "
        "of instrument movement — exceeding the natural range of the human wrist. Key applications include "
        "prostatectomy, hysterectomy, cardiac valve repair, and colorectal surgery.", body))

    story.append(Paragraph("2.2  Clinical Benefits", h2))
    benefits = [
        ("Precision", "Tremor filtration and motion scaling allow movements as fine as 0.1 mm."),
        ("Minimally Invasive", "Smaller incisions reduce blood loss, infection risk, and recovery time."),
        ("Reduced Fatigue", "Surgeons operate from an ergonomic console, reducing procedural fatigue."),
        ("Remote Surgery", "5G-connected systems enable teleoperated surgery across long distances."),
    ]
    story.append(info_table([[Paragraph(k, base["Normal"]), Paragraph(v, body)] for k, v in benefits]))
    story.append(Spacer(1, 8))

    story.append(Paragraph("2.3  Emerging Autonomous Systems", h2))
    story.append(Paragraph(
        "Beyond teleoperation, research institutions such as Johns Hopkins University have developed the "
        "Smart Tissue Autonomous Robot (STAR), which demonstrated the ability to perform laparoscopic "
        "intestinal anastomosis autonomously, outperforming human surgeons on consistency metrics in "
        "controlled trials (Saeidi et al., 2022). Though full clinical autonomy remains years away, "
        "these results validate the trajectory toward AI-assisted autonomous surgery.", body))

    # ── SECTION 3: REHABILITATION ──
    story.append(PageBreak())
    story.append(section_banner("3.  REHABILITATION ROBOTICS"))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        "Rehabilitation robotics focuses on restoring motor function in patients who have suffered strokes, "
        "spinal cord injuries, or limb injuries. These devices work by providing consistent, repetitive, "
        "and measurable therapy that accelerates neuroplasticity — the brain's ability to form new neural "
        "pathways in response to repetitive movement.", body))

    story.append(Paragraph("3.1  Exoskeleton-Based Rehabilitation", h2))
    story.append(Paragraph(
        "Powered exoskeletons such as the EksoGT (Ekso Bionics) and ReWalk (ReWalk Robotics) strap onto "
        "patients with lower-limb paralysis, providing motorised joint support to enable standing and "
        "walking. Clinical studies show that patients using these devices exhibit significantly improved "
        "walking speed, endurance, and quality of life scores compared to conventional therapy alone "
        "(Louie &amp; Eng, 2016).", body))

    story.append(Paragraph("3.2  Upper-Limb Robotic Therapy", h2))
    story.append(Paragraph(
        "The MIT-Manus (now InMotion ARM) is a planar robot that guides stroke patients' arms through "
        "therapeutic movements. Controlled clinical trials conducted over two decades confirm statistically "
        "significant improvements in motor impairment scores (Fugl-Meyer Assessment) in robot-assisted "
        "groups versus conventional physical therapy. The device adjusts resistance and assistance dynamically "
        "based on real-time EMG and force feedback, enabling personalised therapy intensity.", body))

    story.append(Paragraph("3.3  Soft Robotic Gloves", h2))
    story.append(Paragraph(
        "Pneumatically actuated soft robotic gloves (e.g., Bioservo Carbonhand, SEM Glove) assist patients "
        "with reduced hand grip strength — common in stroke survivors and those with ALS or muscular "
        "dystrophy. The gloves amplify grip force using air-powered tendons, enabling activities of daily "
        "living (ADL) such as holding cups, cutlery, and writing instruments.", body))

    # ── SECTION 4: DIAGNOSTIC SYSTEMS ──
    story.append(section_banner("4.  DIAGNOSTIC & AI-ASSISTED ROBOTIC SYSTEMS"))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        "The convergence of robotics, computer vision, and artificial intelligence has produced systems "
        "capable of performing and interpreting diagnostic procedures with remarkable accuracy.", body))
    story.append(Paragraph(
        "Robotic bronchoscopy systems such as the Monarch Platform (Auris Health, a J&amp;J company) "
        "navigate through the branching airways of the lung using real-time electromagnetic navigation "
        "and shape-sensing technology, enabling biopsy of peripheral lung nodules that were previously "
        "inaccessible without open surgery. Combined with AI image analysis, these systems reduce "
        "time-to-diagnosis for early-stage lung cancer.", body))
    story.append(Paragraph(
        "In pathology, AI-powered robotic microscopy platforms such as those developed by PathAI and Paige "
        "use deep learning to analyse histology slides, detecting cancer with accuracy matching or exceeding "
        "board-certified pathologists in specific tasks. The robotic slide-scanning element enables "
        "high-throughput digital pathology workflows.", body))

    # ── SECTION 5: PROSTHETICS ──
    story.append(PageBreak())
    story.append(section_banner("5.  ROBOTIC PROSTHETICS & EXOSKELETONS"))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        "Myoelectric prosthetic limbs are robotic devices controlled by electrical signals from residual "
        "limb muscles (EMG signals). Modern systems such as the LUKE Arm (Mobius Bionics) and i-limb "
        "(Össur) incorporate multiple independently actuated fingers, providing patients with "
        "unprecedented dexterity. DARPA-funded research has further enabled mind-controlled prosthetics "
        "through brain-computer interfaces (BCI), where electrode arrays implanted in the motor cortex "
        "send signals directly to the prosthetic.", body))
    story.append(Paragraph(
        "Notable milestones include the 2015 demonstration at the University of Pittsburgh where a "
        "tetraplegic patient was able to feel sensations through a BCI-connected robotic arm, marking "
        "a landmark in bidirectional prosthetic sensory feedback (Flesher et al., 2016).", body))

    pros_data = [
        ["Prosthetic Type", "Technology", "Key Benefit"],
        ["Myoelectric Hand", "EMG signal control", "Natural grip patterns"],
        ["LUKE Arm", "Multi-axis motorised joints", "Complex ADL tasks"],
        ["BCI Prosthetic", "Neural implant + ML", "Thought-controlled motion"],
        ["Soft Exosuit", "Textile actuators", "Lightweight, wearable"],
    ]
    pros_rows = []
    for i, row in enumerate(pros_data):
        style = base["Normal"] if i == 0 else body
        pros_rows.append([Paragraph(c, style) for c in row])
    pt = Table(pros_rows, colWidths=[5*cm, 5.5*cm, 5.5*cm])
    pt.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,0), BLUE_DARK),
        ("TEXTCOLOR",     (0,0), (-1,0), WHITE),
        ("FONTNAME",      (0,0), (-1,0), "Helvetica-Bold"),
        ("FONTSIZE",      (0,0), (-1,-1), 10),
        ("ROWBACKGROUNDS",(0,1), (-1,-1), [WHITE, BLUE_LIGHT]),
        ("GRID",          (0,0), (-1,-1), 0.5, colors.HexColor("#B0BEC5")),
        ("TOPPADDING",    (0,0), (-1,-1), 6),
        ("BOTTOMPADDING", (0,0), (-1,-1), 6),
        ("LEFTPADDING",   (0,0), (-1,-1), 8),
        ("VALIGN",        (0,0), (-1,-1), "MIDDLE"),
    ]))
    story.append(pt)
    story.append(Paragraph("Table 1: Comparison of Robotic Prosthetic Technologies", caption))

    # ── SECTION 6: PHARMACY & LAB ──
    story.append(section_banner("6.  PHARMACY & LABORATORY AUTOMATION"))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        "Hospital pharmacy automation using robotic dispensing systems (e.g., Omnicell, BD Pyxis) "
        "has significantly reduced medication dispensing errors — a leading cause of preventable patient "
        "harm. These systems automatically select, package, and label medications, interfacing with "
        "electronic health records (EHR) to verify prescriptions before dispensing. Studies report "
        "error-rate reductions of up to 85% compared to manual dispensing (Poon et al., 2010).", body))
    story.append(Paragraph(
        "In clinical laboratories, robotic total laboratory automation (TLA) systems handle specimen "
        "transport, centrifugation, aliquoting, and analysis with minimal human intervention. Vendors "
        "such as Roche, Beckman Coulter, and Siemens offer TLA solutions that process thousands of "
        "samples daily with consistent turnaround times, supporting high-volume diagnostics.", body))

    # ── SECTION 7: CHALLENGES ──
    story.append(PageBreak())
    story.append(section_banner("7.  CHALLENGES AND ETHICAL CONSIDERATIONS"))
    story.append(Spacer(1, 6))

    challenges = [
        ("Cost & Accessibility",
         "Robotic surgical systems cost USD 1–2.5 million each, with annual maintenance fees of "
         "USD 100,000+. This restricts access to well-funded hospitals in affluent regions, widening "
         "healthcare inequality between high- and low-income countries."),
        ("Regulatory Approval",
         "Medical robotic devices must pass rigorous FDA (USA) or CE marking (EU) approval processes "
         "that can take 5–10 years. The pace of regulatory review struggles to keep up with rapid "
         "technological innovation."),
        ("Training Requirements",
         "Surgeons require extensive simulation-based training before operating robotic systems. "
         "There is currently no standardised global credentialing framework for robotic surgery."),
        ("Liability & Ethics",
         "If an autonomous or semi-autonomous robot causes patient harm, legal liability is unclear "
         "— manufacturer, hospital, or surgeon? Ethical frameworks for AI decision-making in clinical "
         "settings remain under-developed."),
        ("Data Security",
         "Networked surgical and diagnostic robots create cybersecurity vulnerabilities. Unauthorised "
         "access to robotic systems mid-procedure could have life-threatening consequences."),
    ]
    for title_c, desc in challenges:
        story.append(Paragraph(f"<b>{title_c}:</b> {desc}", bullet_style))
        story.append(Spacer(1, 4))

    # ── SECTION 8: FUTURE TRENDS ──
    story.append(section_banner("8.  FUTURE TRENDS"))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        "The next decade of healthcare robotics will be shaped by several converging technological forces:", body))
    trends = [
        ("AI and Machine Learning",
         "Deep learning models will enable robots to interpret intraoperative imaging in real time, "
         "providing surgeons with predictive guidance and anomaly alerts."),
        ("Micro and Nano Robotics",
         "Sub-millimetre robotic capsules and nano-particles are under development to navigate the "
         "bloodstream, delivering targeted drug payloads to tumour sites — an approach showing "
         "promise in early-stage cancer therapy."),
        ("5G-Enabled Telesurgery",
         "Ultra-low-latency 5G networks will make remote surgery across continents practically viable, "
         "extending specialist surgical care to rural and underserved populations."),
        ("Collaborative Robots (Cobots)",
         "Lightweight, force-sensitive cobots will assist nurses in patient handling, reducing "
         "musculoskeletal injuries — the leading cause of occupational disability among healthcare workers."),
        ("Digital Twins",
         "Patient-specific digital anatomical models will allow robotic surgical systems to plan and "
         "rehearse procedures virtually before performing them physically, reducing intraoperative risk."),
    ]
    story.append(info_table([[Paragraph(k, base["Normal"]), Paragraph(v, body)] for k, v in trends]))

    # ── SECTION 9: CONCLUSION ──
    story.append(PageBreak())
    story.append(section_banner("9.  CONCLUSION"))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        "Robotics has transitioned from an experimental curiosity to an indispensable component of modern "
        "healthcare delivery. Across surgery, rehabilitation, diagnostics, prosthetics, and pharmacy, "
        "robotic systems have demonstrably improved patient outcomes, reduced procedural errors, and "
        "extended the capabilities of clinical professionals. The field is advancing rapidly, with "
        "AI-driven autonomy, miniaturisation, and remote connectivity opening new frontiers of medical "
        "possibility.", body))
    story.append(Paragraph(
        "However, realising the full potential of healthcare robotics demands concerted effort to address "
        "cost barriers, regulatory modernisation, professional training standardisation, and robust ethical "
        "frameworks for AI clinical decision-making. As these challenges are progressively resolved, "
        "robotics will play an increasingly central role in achieving equitable, high-quality, and "
        "scalable healthcare for all.", body))
    story.append(highlight_box(Paragraph(
        "<b>Summary:</b> Healthcare robotics encompasses surgical systems (da Vinci, STAR), rehabilitation "
        "exoskeletons, AI-assisted diagnostics, myoelectric prosthetics, and pharmacy automation — collectively "
        "improving precision, reducing errors, and expanding access to specialised care.", body)))

    # ── SECTION 10: REFERENCES ──
    story.append(Spacer(1, 10))
    story.append(section_banner("10.  REFERENCES"))
    story.append(Spacer(1, 8))
    refs = [
        "[1] Grand View Research (2024). Healthcare Robotics Market Size, Share & Trends Analysis Report. "
        "Grand View Research Inc.",
        "[2] Saeidi, H., et al. (2022). Autonomous robotic laparoscopic surgery for intestinal anastomosis. "
        "Science Robotics, 7(62), eabj2908.",
        "[3] Louie, D.R., & Eng, J.J. (2016). Powered robotic exoskeletons in post-stroke rehabilitation "
        "of gait. Journal of NeuroEngineering and Rehabilitation, 13(1), 53.",
        "[4] Flesher, S.N., et al. (2016). Intracortical microstimulation of human somatosensory cortex. "
        "Science Translational Medicine, 8(361), 361ra141.",
        "[5] Poon, E.G., et al. (2010). Medication dispensing errors and potential adverse drug events "
        "before and after implementing bar code technology. Annals of Internal Medicine, 145(6), 426–434.",
        "[6] Intuitive Surgical (2024). Annual Report 2023. Sunnyvale, CA: Intuitive Surgical Inc.",
        "[7] WHO (2023). Global Patient Safety Action Plan 2021–2030. World Health Organization, Geneva.",
        "[8] Siciliano, B., et al. (2016). Robotics: Modelling, Planning and Control. Springer-Verlag, London.",
        "[9] Topol, E.J. (2019). High-performance medicine: the convergence of human and artificial "
        "intelligence. Nature Medicine, 25, 44–56.",
        "[10] DARPA (2022). Revolutionising Prosthetics Program — Final Project Report. U.S. Dept. of Defense.",
    ]
    for r in refs:
        story.append(Paragraph(r, ref_style))
        story.append(Spacer(1, 3))

    doc.build(story)
    print("Task 1 PDF built successfully.")

build()
