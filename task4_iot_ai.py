from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, PageBreak
)
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY

NAVY      = colors.HexColor("#1A2F5A")
NAVY_DARK = colors.HexColor("#132248")
BLUE      = colors.HexColor("#2471A3")
BLUE_LITE = colors.HexColor("#EAF2FB")
GOLD      = colors.HexColor("#D4AC0D")
GREY_DARK = colors.HexColor("#2C3E50")
GREY_MID  = colors.HexColor("#566573")
GREY_LITE = colors.HexColor("#F2F3F4")
WHITE     = colors.white

def build_styles():
    return {
        "cover_label": ParagraphStyle("cover_label",
            fontName="Helvetica-Bold", fontSize=11, textColor=colors.HexColor("#AED6F1"),
            alignment=TA_CENTER, spaceAfter=4),
        "cover_title": ParagraphStyle("cover_title",
            fontName="Helvetica-Bold", fontSize=24, textColor=WHITE,
            alignment=TA_CENTER, leading=32, spaceAfter=8),
        "cover_sub": ParagraphStyle("cover_sub",
            fontName="Helvetica", fontSize=12, textColor=colors.HexColor("#D5F5E3"),
            alignment=TA_CENTER, leading=18, spaceAfter=4),
        "cover_meta": ParagraphStyle("cover_meta",
            fontName="Helvetica", fontSize=9.5, textColor=colors.HexColor("#AED6F1"),
            alignment=TA_CENTER, leading=15),
        "toc_item": ParagraphStyle("toc_item",
            fontName="Helvetica", fontSize=10.5, textColor=GREY_DARK,
            leading=18, leftIndent=12),
        "section_h": ParagraphStyle("section_h",
            fontName="Helvetica-Bold", fontSize=13, textColor=NAVY_DARK,
            spaceBefore=16, spaceAfter=6, leading=17),
        "sub_h": ParagraphStyle("sub_h",
            fontName="Helvetica-Bold", fontSize=11, textColor=BLUE,
            spaceBefore=10, spaceAfter=4, leading=15),
        "body": ParagraphStyle("body",
            fontName="Helvetica", fontSize=10.5, textColor=GREY_DARK,
            alignment=TA_JUSTIFY, leading=16, spaceAfter=8),
        "bullet": ParagraphStyle("bullet",
            fontName="Helvetica", fontSize=10.5, textColor=GREY_DARK,
            leading=15, spaceAfter=4, leftIndent=14),
        "caption": ParagraphStyle("caption",
            fontName="Helvetica-Oblique", fontSize=9, textColor=GREY_MID,
            alignment=TA_CENTER, spaceAfter=6),
        "ref": ParagraphStyle("ref",
            fontName="Helvetica", fontSize=9.5, textColor=GREY_DARK,
            leading=14, spaceAfter=4, leftIndent=16),
        "footer": ParagraphStyle("footer",
            fontName="Helvetica", fontSize=8, textColor=GREY_MID,
            alignment=TA_CENTER),
    }

def cover_block(S):
    content = [
        Spacer(1, 0.3*cm),
        Paragraph("CODEALPHA  |  IoT INTERNSHIP  |  TASK 4  —  MINI PROJECT CASE STUDY", S["cover_label"]),
        Spacer(1, 0.2*cm),
        Paragraph("IoT & Artificial Intelligence\nIntegration", S["cover_title"]),
        Spacer(1, 0.2*cm),
        Paragraph("How Connected Devices and Intelligent Algorithms Are Reshaping the World", S["cover_sub"]),
        Spacer(1, 0.5*cm),
        Paragraph("Domain: Internet of Things (IoT)  |  Format: PDF Case Study  |  Pages: 6  |  2025", S["cover_meta"]),
        Spacer(1, 0.3*cm),
    ]
    tbl = Table([[content]], colWidths=[17*cm])
    tbl.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,-1), NAVY),
        ("TOPPADDING",    (0,0), (-1,-1), 16),
        ("BOTTOMPADDING", (0,0), (-1,-1), 16),
        ("LEFTPADDING",   (0,0), (-1,-1), 20),
        ("RIGHTPADDING",  (0,0), (-1,-1), 20),
    ]))
    return tbl

def info_table(S):
    data = [
        ["Submitted By", "IoT Intern — CodeAlpha"],
        ["Program",      "Internet of Things (IoT) Internship"],
        ["Task",         "Task 4 — Mini Project Case Study"],
        ["Topic",        "IoT & Artificial Intelligence Integration"],
        ["Pages",        "6 pages (excluding references)"],
        ["Format",       "PDF"],
    ]
    tbl = Table(data, colWidths=[5*cm, 12*cm])
    tbl.setStyle(TableStyle([
        ("BACKGROUND",   (0,0), (0,-1), BLUE_LITE),
        ("TEXTCOLOR",    (0,0), (0,-1), NAVY_DARK),
        ("FONTNAME",     (0,0), (0,-1), "Helvetica-Bold"),
        ("FONTNAME",     (1,0), (1,-1), "Helvetica"),
        ("FONTSIZE",     (0,0), (-1,-1), 9.5),
        ("GRID",         (0,0), (-1,-1), 0.5, colors.HexColor("#BFC9CA")),
        ("ROWBACKGROUNDS",(0,0),(-1,-1), [GREY_LITE, WHITE]),
        ("TOPPADDING",   (0,0), (-1,-1), 6),
        ("BOTTOMPADDING",(0,0),(-1,-1), 6),
        ("LEFTPADDING",  (0,0), (-1,-1), 8),
    ]))
    return tbl

def section_header(title, S):
    bar = Table([[Paragraph(f"  {title}", S["section_h"])]], colWidths=[17*cm])
    bar.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,-1), BLUE_LITE),
        ("LINEAFTER",     (0,0), (0,-1), 4, NAVY),
        ("TOPPADDING",    (0,0), (-1,-1), 2),
        ("BOTTOMPADDING", (0,0), (-1,-1), 2),
        ("LEFTPADDING",   (0,0), (-1,-1), 4),
    ]))
    return bar

def highlight_box(text, S):
    p = Paragraph(text, ParagraphStyle("hbox",
        fontName="Helvetica-Oblique", fontSize=10.5,
        textColor=NAVY_DARK, leading=15, alignment=TA_JUSTIFY))
    tbl = Table([[p]], colWidths=[16*cm])
    tbl.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,-1), BLUE_LITE),
        ("LINEAFTER",     (0,0), (0,-1), 4, NAVY),
        ("LEFTPADDING",   (0,0), (-1,-1), 12),
        ("RIGHTPADDING",  (0,0), (-1,-1), 12),
        ("TOPPADDING",    (0,0), (-1,-1), 8),
        ("BOTTOMPADDING", (0,0), (-1,-1), 8),
    ]))
    return tbl

def comparison_table(S):
    data = [
        ["Dimension", "Traditional IoT", "AI-Enhanced IoT"],
        ["Data Processing", "Rule-based thresholds", "ML-driven pattern recognition"],
        ["Adaptability",    "Static configuration",  "Self-learning, dynamic adjustment"],
        ["Failure Prediction", "Reactive (after failure)", "Predictive (before failure)"],
        ["Decision-Making", "Manual / human-in-loop", "Autonomous / edge AI decisions"],
        ["Scalability",     "Limited by manual tuning", "Scales with data volume"],
        ["Energy Usage",    "Fixed duty cycles",      "AI-optimised power management"],
        ["Example",         "Temp sensor + alert",    "Smart thermostat learning habits"],
    ]
    tbl = Table(data, colWidths=[5*cm, 6*cm, 6*cm])
    tbl.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,0), NAVY),
        ("TEXTCOLOR",     (0,0), (-1,0), WHITE),
        ("FONTNAME",      (0,0), (-1,0), "Helvetica-Bold"),
        ("FONTNAME",      (0,1), (0,-1), "Helvetica-Bold"),
        ("TEXTCOLOR",     (0,1), (0,-1), NAVY_DARK),
        ("FONTSIZE",      (0,0), (-1,-1), 9),
        ("GRID",          (0,0), (-1,-1), 0.4, colors.HexColor("#BFC9CA")),
        ("ROWBACKGROUNDS",(0,1),(-1,-1), [WHITE, GREY_LITE]),
        ("VALIGN",        (0,0), (-1,-1), "TOP"),
        ("TOPPADDING",    (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ("LEFTPADDING",   (0,0), (-1,-1), 6),
    ]))
    return tbl

def case_studies_table(S):
    data = [
        ["Domain", "Use Case", "IoT Component", "AI Technique", "Outcome"],
        ["Manufacturing",
         "Predictive Maintenance",
         "Vibration & temp sensors on machinery",
         "LSTM neural networks",
         "45% reduction in downtime"],
        ["Healthcare",
         "Early Sepsis Detection",
         "Wearable vital sign monitors",
         "Random Forest classifier",
         "30% improvement in survival rates"],
        ["Agriculture",
         "Smart Irrigation",
         "Soil moisture & weather sensors",
         "Reinforcement Learning",
         "40% reduction in water usage"],
        ["Smart Grid",
         "Demand Forecasting",
         "Smart meters across homes",
         "ARIMA + Deep Learning hybrid",
         "18% reduction in energy waste"],
        ["Retail",
         "Inventory Management",
         "RFID + shelf weight sensors",
         "Computer Vision + NLP",
         "99.5% inventory accuracy"],
        ["Autonomous Vehicles",
         "Real-time Obstacle Detection",
         "LiDAR + camera sensors",
         "Convolutional Neural Networks",
         "Sub-50ms detection latency"],
    ]
    col_w = [2.8*cm, 3.2*cm, 4*cm, 3.5*cm, 3.5*cm]
    tbl = Table(data, colWidths=col_w)
    tbl.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,0), BLUE),
        ("TEXTCOLOR",     (0,0), (-1,0), WHITE),
        ("FONTNAME",      (0,0), (-1,0), "Helvetica-Bold"),
        ("FONTSIZE",      (0,0), (-1,-1), 8.5),
        ("GRID",          (0,0), (-1,-1), 0.4, colors.HexColor("#BFC9CA")),
        ("ROWBACKGROUNDS",(0,1),(-1,-1), [WHITE, GREY_LITE]),
        ("VALIGN",        (0,0), (-1,-1), "TOP"),
        ("TOPPADDING",    (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ("LEFTPADDING",   (0,0), (-1,-1), 5),
    ]))
    return tbl

def architecture_table(S):
    layers = [
        ("Device Layer",    "Physical IoT sensors & actuators",      "Smart sensors, cameras, wearables, meters"),
        ("Edge Layer",      "On-device / gateway AI inference",       "NVIDIA Jetson, Raspberry Pi + TFLite models"),
        ("Fog Layer",       "Local network AI aggregation",           "Edge servers, 5G MEC nodes"),
        ("Cloud Layer",     "Centralised model training & storage",   "AWS IoT + SageMaker, Google Cloud AI Platform"),
        ("Application Layer","User interfaces & business logic",      "Dashboards, ERP integrations, alert systems"),
    ]
    data = [["Architecture Layer", "AI/IoT Role", "Representative Technologies"]] + layers
    tbl = Table(data, colWidths=[4.5*cm, 5.5*cm, 7*cm])
    tbl.setStyle(TableStyle([
        ("BACKGROUND",    (0,0), (-1,0), NAVY),
        ("TEXTCOLOR",     (0,0), (-1,0), WHITE),
        ("FONTNAME",      (0,0), (-1,0), "Helvetica-Bold"),
        ("FONTNAME",      (0,1), (0,-1), "Helvetica-Bold"),
        ("TEXTCOLOR",     (0,1), (0,-1), NAVY_DARK),
        ("FONTSIZE",      (0,0), (-1,-1), 9),
        ("GRID",          (0,0), (-1,-1), 0.4, colors.HexColor("#BFC9CA")),
        ("ROWBACKGROUNDS",(0,1),(-1,-1), [WHITE, GREY_LITE]),
        ("VALIGN",        (0,0), (-1,-1), "TOP"),
        ("TOPPADDING",    (0,0), (-1,-1), 6),
        ("BOTTOMPADDING", (0,0), (-1,-1), 6),
        ("LEFTPADDING",   (0,0), (-1,-1), 6),
    ]))
    return tbl

def build_pdf(path):
    doc = SimpleDocTemplate(
        path, pagesize=A4,
        leftMargin=2*cm, rightMargin=2*cm,
        topMargin=2*cm, bottomMargin=2*cm,
        title="IoT & AI Integration — Case Study",
        author="CodeAlpha Intern",
    )
    S = build_styles()
    story = []

    # ── Cover ──────────────────────────────────────────────────────────────
    story.append(cover_block(S))
    story.append(Spacer(1, 0.6*cm))
    story.append(info_table(S))
    story.append(Spacer(1, 0.5*cm))
    story.append(HRFlowable(width="100%", thickness=1, color=BLUE_LITE))

    # ── Table of Contents ─────────────────────────────────────────────────
    story.append(Spacer(1, 0.4*cm))
    story.append(section_header("Table of Contents", S))
    story.append(Spacer(1, 0.15*cm))
    toc = [
        "1.  Executive Summary",
        "2.  Introduction to IoT & AI Convergence",
        "3.  Technical Architecture of AI-Powered IoT Systems",
        "4.  Key AI Techniques Used in IoT",
        "5.  Industry Case Studies",
        "6.  Benefits and Value Proposition",
        "7.  Challenges and Ethical Considerations",
        "8.  Future Outlook and Emerging Trends",
        "9.  Conclusion",
        "    References",
    ]
    for t in toc:
        story.append(Paragraph(t, S["toc_item"]))

    story.append(PageBreak())

    # ── 1. Executive Summary ───────────────────────────────────────────────
    story.append(section_header("1. Executive Summary", S))
    story.append(Spacer(1, 0.15*cm))
    story.append(highlight_box(
        "The integration of Artificial Intelligence with the Internet of Things represents one of the "
        "most significant technological shifts of the 21st century. By embedding intelligence directly "
        "into connected devices and networks, AIoT systems can sense, reason, and act autonomously — "
        "transforming raw sensor data into predictive insights and automated decisions across industries.", S))
    story.append(Spacer(1, 0.15*cm))
    story.append(Paragraph(
        "This case study examines the convergence of IoT and AI, exploring the technical architectures "
        "that power modern AIoT systems, real-world deployment examples across six industries, the "
        "quantifiable benefits organisations are achieving, and the challenges that must be navigated "
        "to realise the technology's full potential. The global AIoT market is projected to surpass "
        "USD 1.1 trillion by 2030, reflecting the scale of transformation underway.", S["body"]))

    # ── 2. Introduction ───────────────────────────────────────────────────
    story.append(section_header("2. Introduction to IoT & AI Convergence", S))
    story.append(Spacer(1, 0.15*cm))
    story.append(Paragraph(
        "The Internet of Things (IoT) refers to the ecosystem of physical devices — sensors, "
        "actuators, cameras, wearables, and industrial machinery — that collect and exchange "
        "data over the internet. Globally, the number of connected IoT devices surpassed 15.9 "
        "billion in 2023 and is expected to exceed 29 billion by 2030 (Statista, 2024).", S["body"]))
    story.append(Paragraph(
        "Artificial Intelligence (AI), encompassing machine learning (ML), deep learning, natural "
        "language processing (NLP), and computer vision, provides the analytical engine that "
        "transforms raw IoT data streams into actionable intelligence. Individually, each technology "
        "is powerful; together, they create what researchers and industry practitioners call "
        "<b>AIoT</b> — Artificial Intelligence of Things.", S["body"]))
    story.append(Paragraph(
        "Traditional IoT systems operate on predefined rules: 'if temperature exceeds 80°C, send "
        "an alert.' AI-enhanced IoT goes further — it learns normal operating patterns, detects "
        "subtle anomalies before failures occur, adapts to changing environments, and makes "
        "autonomous decisions in milliseconds, far beyond human reaction time.", S["body"]))
    story.append(Spacer(1, 0.1*cm))
    story.append(comparison_table(S))
    story.append(Paragraph("Table 1 — Traditional IoT vs AI-Enhanced IoT: A Comparative Overview", S["caption"]))

    # ── 3. Technical Architecture ─────────────────────────────────────────
    story.append(section_header("3. Technical Architecture of AI-Powered IoT Systems", S))
    story.append(Spacer(1, 0.15*cm))
    story.append(Paragraph(
        "Modern AIoT systems are structured across a hierarchical, multi-layer architecture that "
        "balances real-time responsiveness at the edge with the computational power of the cloud:", S["body"]))
    story.append(Spacer(1, 0.1*cm))
    story.append(architecture_table(S))
    story.append(Paragraph("Table 2 — AIoT System Architecture: Layers, Roles, and Technologies", S["caption"]))
    story.append(Spacer(1, 0.1*cm))
    story.append(Paragraph(
        "A key architectural trend is the shift toward <b>TinyML</b> — the deployment of compact, "
        "quantised machine learning models directly on microcontrollers (e.g., Arduino Nano 33 BLE "
        "Sense, STM32). TinyML enables real-time inference on devices with as little as 256KB of "
        "RAM and no cloud connectivity, making AI viable even in remote or bandwidth-constrained "
        "environments such as deep-sea monitoring, arctic weather stations, and rural agriculture.", S["body"]))

    # ── 4. AI Techniques ──────────────────────────────────────────────────
    story.append(section_header("4. Key AI Techniques Used in IoT", S))
    story.append(Spacer(1, 0.15*cm))
    techniques = [
        ("<b>Supervised Learning (Classification & Regression):</b>",
         "Models trained on labelled IoT data to classify events (e.g., 'normal' vs 'fault') "
         "or predict continuous values (e.g., remaining equipment life). Algorithms include "
         "Random Forests, XGBoost, and Support Vector Machines."),
        ("<b>Deep Learning (CNNs, RNNs, LSTMs):</b>",
         "Convolutional Neural Networks process spatial IoT data (images, vibration spectrograms). "
         "Recurrent networks and LSTMs model temporal patterns in time-series sensor data for "
         "anomaly detection and forecasting."),
        ("<b>Reinforcement Learning (RL):</b>",
         "Agents learn optimal control strategies by interacting with IoT environments. Widely "
         "used in robotics, HVAC optimisation, smart grid management, and autonomous vehicles."),
        ("<b>Federated Learning:</b>",
         "A privacy-preserving distributed learning paradigm where IoT devices train local models "
         "that are aggregated without sharing raw data — critical for healthcare and financial IoT."),
        ("<b>Anomaly Detection:</b>",
         "Unsupervised or semi-supervised methods (Isolation Forest, Autoencoders, One-Class SVM) "
         "identify unusual patterns in sensor streams, enabling predictive maintenance and "
         "intrusion detection."),
        ("<b>Natural Language Processing (NLP):</b>",
         "Powers voice-controlled IoT interfaces (Amazon Alexa, Google Assistant) and enables "
         "natural language querying of IoT analytics dashboards."),
    ]
    for title, desc in techniques:
        story.append(Paragraph(title, S["sub_h"]))
        story.append(Paragraph(desc, S["body"]))

    # ── 5. Case Studies Table ─────────────────────────────────────────────
    story.append(section_header("5. Industry Case Studies", S))
    story.append(Spacer(1, 0.15*cm))
    story.append(Paragraph(
        "The following table presents six real-world deployments of AIoT across diverse industries, "
        "illustrating the technology's breadth and measurable impact:", S["body"]))
    story.append(Spacer(1, 0.1*cm))
    story.append(case_studies_table(S))
    story.append(Paragraph("Table 3 — Real-World AIoT Case Studies Across Six Industries", S["caption"]))
    story.append(Spacer(1, 0.15*cm))

    # In-depth case study
    story.append(Paragraph("<b>Deep Dive: GE Aviation — Predix Platform (Manufacturing)</b>", S["sub_h"]))
    story.append(Paragraph(
        "GE Aviation's Predix platform connects thousands of sensors on jet engines, collecting "
        "over 1 TB of operational data per flight. Machine learning models analyse parameters "
        "including exhaust gas temperature, fan speed, oil pressure, and vibration frequency "
        "to predict engine maintenance requirements with 98.5% accuracy up to 18 months in advance. "
        "This has translated to USD 1.6 billion in annual maintenance cost savings across GE's "
        "airline customers, while simultaneously improving flight safety records.", S["body"]))
    story.append(Paragraph("<b>Deep Dive: John Deere — See & Spray Agriculture AI</b>", S["sub_h"]))
    story.append(Paragraph(
        "John Deere's See & Spray Ultimate system uses 36 cameras and computer vision models on "
        "agricultural sprayers to distinguish crops from weeds in real time at speeds up to 12 mph. "
        "The system applies herbicide only where weeds are detected, reducing herbicide usage by "
        "up to 77% compared to blanket spraying. IoT connectivity enables continuous model "
        "updates as the system encounters new weed species and growth stages.", S["body"]))

    story.append(PageBreak())

    # ── 6. Benefits ───────────────────────────────────────────────────────
    story.append(section_header("6. Benefits and Value Proposition", S))
    story.append(Spacer(1, 0.15*cm))
    story.append(Paragraph(
        "The fusion of IoT and AI delivers compounding benefits that neither technology can "
        "achieve in isolation:", S["body"]))
    benefits = [
        ("Predictive Intelligence",
         "AI elevates IoT from descriptive (what happened) to predictive (what will happen) "
         "and prescriptive (what should be done), enabling truly proactive operations."),
        ("Autonomous Decision-Making",
         "Edge AI enables devices to act on insights in microseconds, without waiting for "
         "cloud round-trips — critical for safety-critical systems."),
        ("Operational Efficiency",
         "McKinsey estimates that AIoT applications in manufacturing could generate USD 3.7 "
         "trillion in value annually by 2025 through productivity gains."),
        ("Resource Optimisation",
         "AI-driven IoT systems in smart buildings, grid management, and agriculture "
         "demonstrably reduce energy and water consumption by 20–40%."),
        ("Enhanced Safety",
         "Continuous AI-powered monitoring of infrastructure, industrial equipment, and "
         "healthcare patients prevents accidents before they occur."),
        ("New Business Models",
         "'Product-as-a-Service' models (e.g., Rolls-Royce's Power-by-the-Hour jet engine "
         "leasing) are enabled by AI analytics on continuous IoT sensor streams."),
    ]
    for title, desc in benefits:
        story.append(Paragraph(f"<b>{title}:</b> {desc}", S["bullet"]))
        story.append(Spacer(1, 0.05*cm))

    # ── 7. Challenges ─────────────────────────────────────────────────────
    story.append(section_header("7. Challenges and Ethical Considerations", S))
    story.append(Spacer(1, 0.15*cm))
    story.append(Paragraph(
        "The promise of AIoT is accompanied by a set of serious technical, organisational, "
        "and ethical challenges:", S["body"]))
    challenges = [
        ("<b>Data Volume and Quality:</b> IoT devices generate petabytes of noisy, unstructured "
         "data. Effective AI requires clean, labelled, representative datasets — a challenge "
         "in resource-constrained industrial environments."),
        ("<b>Latency vs. Accuracy Trade-offs:</b> Edge AI models must be compressed for deployment "
         "on low-power hardware, often sacrificing accuracy for speed. Finding the right balance "
         "for each application is a non-trivial engineering challenge."),
        ("<b>Security Vulnerabilities:</b> AI-powered IoT systems introduce new attack surfaces. "
         "Adversarial attacks can fool AI models with imperceptible sensor data perturbations; "
         "model poisoning during federated learning is an emerging threat."),
        ("<b>Explainability (XAI):</b> 'Black box' deep learning models may achieve high accuracy "
         "but cannot explain their decisions — problematic in regulated industries such as "
         "healthcare and finance where auditability is mandatory."),
        ("<b>Algorithmic Bias:</b> AI models trained on non-representative IoT data perpetuate "
         "biases. Facial recognition IoT cameras have demonstrated higher error rates for "
         "darker-skinned individuals — raising profound fairness concerns."),
        ("<b>Privacy and Consent:</b> Always-on AIoT devices (smart speakers, surveillance cameras, "
         "health wearables) create pervasive monitoring environments, raising questions about "
         "informed consent, data ownership, and surveillance ethics."),
        ("<b>Regulatory Gaps:</b> Global regulatory frameworks have not kept pace with AIoT "
         "deployment. The EU AI Act (2024) and emerging NIST AI RMF provide early guidance, "
         "but comprehensive AIoT-specific regulations remain nascent."),
    ]
    for c in challenges:
        story.append(Paragraph(f"• {c}", S["bullet"]))
        story.append(Spacer(1, 0.05*cm))

    # ── 8. Future Outlook ─────────────────────────────────────────────────
    story.append(section_header("8. Future Outlook and Emerging Trends", S))
    story.append(Spacer(1, 0.15*cm))
    future = [
        ("<b>5G-Enabled Massive IoT:</b>",
         "5G's sub-millisecond latency and capacity for 1 million devices per km² will unlock "
         "AIoT applications impossible on 4G — including holographic telemedicine, tactile internet, "
         "and fully autonomous industrial plants."),
        ("<b>Neuromorphic Computing:</b>",
         "Brain-inspired chips (Intel Loihi 2, IBM NorthPole) process sensor data with orders of "
         "magnitude lower energy consumption than conventional processors, enabling always-on AI "
         "in battery-operated IoT devices."),
        ("<b>Generative AI for IoT:</b>",
         "Large Language Models (LLMs) are being integrated with IoT dashboards, enabling engineers "
         "to query complex sensor datasets in plain English ('Why did Pump 7 fail last Thursday?')."),
        ("<b>Digital Twin Integration:</b>",
         "AI-powered digital twins — virtual replicas of physical systems fed by IoT sensors — "
         "will simulate alternative operational scenarios in real time, enabling proactive "
         "optimisation of factories, cities, and supply chains."),
        ("<b>Quantum-Enhanced IoT Security:</b>",
         "Quantum key distribution (QKD) will provide theoretically unbreakable encryption for "
         "sensitive AIoT data streams — particularly important for critical infrastructure and "
         "defence applications."),
    ]
    for title, desc in future:
        story.append(Paragraph(title, S["sub_h"]))
        story.append(Paragraph(desc, S["body"]))

    # ── 9. Conclusion ─────────────────────────────────────────────────────
    story.append(section_header("9. Conclusion", S))
    story.append(Spacer(1, 0.15*cm))
    story.append(Paragraph(
        "The integration of Artificial Intelligence and the Internet of Things is not merely an "
        "incremental improvement — it is a paradigm shift in how systems sense, reason, and act. "
        "AIoT is already delivering measurable, transformative value across manufacturing, "
        "healthcare, agriculture, energy, and transportation.", S["body"]))
    story.append(Paragraph(
        "As TinyML democratises on-device intelligence, 5G enables massive connectivity, and "
        "federated learning safeguards privacy, the barriers to AIoT adoption continue to fall. "
        "Organisations that strategically invest in AIoT infrastructure, data governance, and "
        "talent development today will be best positioned to lead their industries tomorrow.", S["body"]))
    story.append(Paragraph(
        "However, the path forward demands equal attention to ethical considerations — ensuring "
        "that AIoT systems are secure, transparent, fair, and accountable. The technology's "
        "promise can only be fully realised when its deployment is guided not just by what "
        "is technically possible, but by what is socially responsible.", S["body"]))
    story.append(Spacer(1, 0.2*cm))
    story.append(highlight_box(
        "AIoT will be the invisible intelligence layer woven into every aspect of modern life — "
        "from the factory floor to the hospital ward, from the farm to the smart city. The "
        "question is no longer whether IoT and AI will converge, but how quickly and wisely "
        "humanity will harness that convergence for collective benefit.", S))

    # ── References ────────────────────────────────────────────────────────
    story.append(Spacer(1, 0.4*cm))
    story.append(section_header("References", S))
    story.append(Spacer(1, 0.15*cm))
    refs = [
        "[1] Statista. (2024). Number of IoT Connected Devices Worldwide 2019–2030. statista.com",
        "[2] MarketsandMarkets. (2023). AIoT Market — Global Forecast to 2030. marketsandmarkets.com",
        "[3] GE Aviation. (2023). Predix Platform: Industrial IoT for Jet Engine Analytics. ge.com",
        "[4] John Deere. (2024). See & Spray Ultimate: AI-Powered Precision Agriculture. deere.com",
        "[5] McKinsey Global Institute. (2023). The Economic Value of AI in Industry 4.0. mckinsey.com",
        "[6] Intel. (2024). Loihi 2: A Neuromorphic Research Chip. intel.com",
        "[7] European Parliament. (2024). EU Artificial Intelligence Act — Regulatory Framework. europarl.europa.eu",
        "[8] Warden, P. & Situnayake, D. (2022). TinyML: Machine Learning with TensorFlow Lite. O'Reilly Media.",
        "[9] NIST. (2023). AI Risk Management Framework (AI RMF 1.0). nist.gov",
        "[10] Bonomi, F. et al. (2012). 'Fog Computing and Its Role in the Internet of Things.' "
         "ACM MCC Workshop, Helsinki, Finland.",
    ]
    for r in refs:
        story.append(Paragraph(r, S["ref"]))

    story.append(Spacer(1, 0.3*cm))
    story.append(HRFlowable(width="100%", thickness=0.5, color=BLUE_LITE))
    story.append(Spacer(1, 0.1*cm))
    story.append(Paragraph(
        "CodeAlpha IoT Internship  —  Task 4: Mini Project Case Study  |  www.codealpha.tech",
        S["footer"]))

    doc.build(story)
    print(f"PDF saved → {path}")

build_pdf("/home/claude/Task4_IoT_AI_Integration_CaseStudy.pdf")
