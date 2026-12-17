"""
Intcom Systems — structured knowledge corpus scraped from intcomsystems.com (Dec 2026).
Each entry: { "id": str, "topic": str, "text": str }
"""

CORPUS = [
    {
        "id": "overview_company",
        "topic": "Company Overview",
        "text": """Intcom Systems is a Mumbai-based authorized IT reseller, technology consultancy, and
System Integrator with over 28 years of experience. The company works at the intersection of cloud,
cybersecurity, digital experience, and enterprise software. Intcom brings together best-in-class
technologies from global partners such as Adobe and Microsoft into cohesive, business-ready solutions.

Key facts:
- Founded: 28+ years ago (est. ~1998)
- Headquarters: Kanakia Wall Street, B Wing, 805A, Andheri - Kurla Road, Chakala, Andheri East,
  Mumbai, Maharashtra 400093, India
- Track record: 100% successful deployment record
- Customer base: 500+ satisfied customers
- Specialization: Multi-vendor technology ecosystem design, integration, and management
- Website: intcomsystems.com
- Contact: sales@intcomsystems.com | +91 9987034227"""
    },
    {
        "id": "overview_partners",
        "topic": "Technology Partners",
        "text": """Intcom Systems is an authorized partner and reseller for the following global technology vendors:

Microsoft — Cloud, Modern Workplace, Security (Gold/authorized partner)
Adobe — Creative Cloud, Document Cloud, Firefly AI, authorized licensing partner
Sophos — Endpoint and email cybersecurity
Palo Alto Networks — Next-generation firewalls, Zero Trust, SASE
Checkpoint — Network security and threat prevention
Fortinet — Network security, SD-WAN
Forcepoint — Data loss prevention, insider threat protection
TeamViewer — Remote support and access
Anaconda — Data science and AI platform
CorelDRAW — Vector graphics and creative tools

Intcom designs and implements cybersecurity solutions across Microsoft Security, Sophos, Palo Alto
Networks, Checkpoint, Fortinet, and Forcepoint, working with globally recognised technology partners
to build cohesive enterprise security ecosystems."""
    },
    {
        "id": "solutions_cloud_azure",
        "topic": "Cloud & Azure Solutions",
        "text": """Intcom Systems Azure and Cloud Solutions — comprehensive offering:

1. Azure Strategy & Consulting
   - Strategic cloud consulting, architecture design, and custom Azure roadmapping
   - Cloud readiness assessments for enterprises

2. Cloud Migration
   - Secure, zero-downtime migration from legacy platforms to Azure
   - End-to-end project management with guaranteed delivery

3. Data & Analytics (Microsoft Fabric & Power BI)
   - Unified data management, SQL-based reporting, and business intelligence
   - Microsoft Fabric implementation and Power BI dashboard development

4. Azure DevOps
   - Automated CI/CD pipelines and custom solution deployment
   - Infrastructure-as-code and DevOps transformation

5. Azure Managed Services (MSP)
   - Continuous monitoring, maintenance, and optimization of Azure environments
   - 24/7 managed cloud support as your MSP partner

6. Azure Virtual Desktop & Windows 365
   - Secure, flexible desktop delivery for remote workforces
   - Virtual desktop infrastructure (VDI) implementation and management

7. Azure Cost Governance
   - Right-sizing, cost governance, and performance management for Azure environments
   - License optimization and cloud spend reduction

Source: intcomsystems.com/solutions"""
    },
    {
        "id": "solutions_modern_workplace",
        "topic": "Modern Workplace / Microsoft 365 Solutions",
        "text": """Intcom Systems Modern Workplace Solutions — Microsoft 365 and collaboration:

1. Microsoft 365 (M365) Consulting & Deployment
   - Modern collaboration and productivity consulting, deployment, and managed services
   - Organisation-wide M365 rollout with change management

2. Microsoft 365 Copilot (AI-Powered Productivity)
   - Organisation-wide AI adoption, deployment, and change management
   - Copilot training, governance, and usage optimization
   - Intcom is a certified M365 Copilot deployment partner

3. SharePoint & Exchange
   - Seamless organisation-wide information management, sharing, and collaboration
   - Intranet portals, document libraries, and email infrastructure

4. Microsoft Teams
   - Integrated voice, video meetings, and messaging
   - From initial deployment to fully managed Teams services

5. Licensing & Optimisation
   - Right-sizing Microsoft licensing estates across M365, Office 365, and Azure
   - Volume licensing advisory, cost reduction, and compliance audits

6. Email Security (Microsoft Defender for Office 365 + Sophos Email)
   - Protecting M365 users from phishing, malware, and business email compromise (BEC)
   - Multi-layer email threat protection

Source: intcomsystems.com/solutions"""
    },
    {
        "id": "solutions_cybersecurity",
        "topic": "Cybersecurity Solutions",
        "text": """Intcom Systems Enterprise Cybersecurity Solutions — integrated security across Mumbai,
Maharashtra, and India:

Intcom delivers cybersecurity consulting, implementation, and managed security services to protect
users, endpoints, networks, applications, cloud environments, and business-critical data.

Key Cybersecurity Services:

1. Zero Trust Security Architecture
   - Identity-based access control, microsegmentation, continuous verification
   - Microsoft Entra (Azure AD) + Palo Alto SASE implementation

2. Endpoint Security
   - Endpoint protection for laptops, desktops, servers, and mobile devices
   - Layered endpoint security, behavioural threat detection, and managed response
   - Sophos Intercept X, Microsoft Defender for Endpoint

3. Network Security
   - Next-generation firewalls (Palo Alto, Checkpoint, Fortinet)
   - SD-WAN and secure network architecture design

4. Email Security
   - Microsoft Defender for Office 365 + Sophos Email Security
   - Anti-phishing, anti-malware, BEC protection

5. Managed Security Services (MSSP)
   - Ongoing monitoring, threat detection, incident response, security optimization
   - 24/7 security operations support

6. Vulnerability Management & Threat Intelligence
   - Continuous vulnerability scanning, identity protection, threat intelligence feeds

7. Data Loss Prevention (Forcepoint)
   - Sensitive data protection and insider threat detection

8. DPDP Act 2023 Compliance
   - India's Digital Personal Data Protection Act 2023 compliance assessment and implementation
   - ISO 27001, SOC 2, GDPR compliance support

9. Shadow AI Detection & Governance
   - AI Security and Governance controls for enterprise AI usage

Partners: Microsoft Security, Sophos, Palo Alto Networks, Checkpoint, Fortinet, Forcepoint

Source: intcomsystems.com/enterprise-cybersecurity-solutions"""
    },
    {
        "id": "solutions_adobe_creative",
        "topic": "Adobe & Creative Solutions",
        "text": """Intcom Systems Adobe & Creative Solutions — authorized Adobe partner:

1. Adobe Creative Cloud
   - Enterprise licensing, deployment, and management of the full Creative Cloud suite
   - Photoshop, Illustrator, InDesign, Premiere Pro, After Effects, etc.

2. Adobe Firefly (Generative AI)
   - AI-powered content creation at enterprise scale
   - Generative fill, text-to-image, creative workflow automation
   - Building AI-powered content creation pipelines

3. Adobe Document Cloud (Acrobat & Sign)
   - Digital document management and legally binding e-signatures
   - PDF workflow automation and enterprise document processing

4. Adobe Experience Cloud (optional advisory)
   - Digital marketing and experience platform advisory

5. CorelDRAW
   - Vector graphics and design platform for organisations needing a Creative Cloud alternative
   - Advising on the right creative platform for each organisation's size and requirements

6. Adobe Licensing Advisory
   - Volume licensing optimisation for Adobe products across the organisation
   - True-Up management and compliance

Intcom sells AI-powered creative tools (Adobe Firefly) to enterprise clients as part of their
Creative Solutions practice.

Source: intcomsystems.com/solutions"""
    },
    {
        "id": "industries_served",
        "topic": "Industries Served",
        "text": """Intcom Systems serves enterprises across the following industries in India:

1. Financial Services (BFSI — Banking, Financial Services, Insurance)
   - RBI cybersecurity mandates drive Zero Trust purchases
   - Palo Alto + Microsoft Entra stack for BFSI compliance
   - DPDP Act compliance is mandatory — Intcom is credentialled

2. Healthcare & Pharmaceutical
   - Cybersecurity requirements surging post-AIIMS ransomware breach
   - M365 Copilot for clinical documentation workflows
   - Adobe Creative Cloud for clinical and marketing content

3. Media & Entertainment
   - Adobe Creative Cloud deployment for content production teams
   - Cloud infrastructure for media workflows

4. Logistics & Supply Chain
   - Cloud and digital transformation for logistics operations
   - Microsoft 365 collaboration for distributed teams

5. Telecommunications
   - Enterprise IT infrastructure and security for telecom companies

6. Real Estate
   - Digital workplace modernization and cloud adoption

7. Manufacturing
   - Azure IoT, predictive maintenance, and operational technology security

8. IT & ITES (Information Technology Enabled Services)
   - Cloud, security, and AI solutions for IT-native companies

9. Retail
   - Omnichannel digital solutions and customer data protection

10. Education
    - Microsoft 365 Education licensing and deployment

Source: intcomsystems.com/industries"""
    },
    {
        "id": "dpdp_compliance",
        "topic": "DPDP Act 2023 Compliance",
        "text": """The Digital Personal Data Protection (DPDP) Act 2023 — India's landmark data privacy law:

What is the DPDP Act?
- India's Digital Personal Data Protection Act 2023 is live and mandatory for all Indian enterprises
- It governs how organisations collect, store, process, and share personal data of Indian citizens
- Non-compliance carries significant penalties

How Intcom Systems Helps with DPDP Compliance:
- Intcom's cybersecurity portfolio already includes DPDP Act compliance capability
- Data classification and mapping of personal data across the organisation
- Technical controls: encryption, access controls, data minimisation
- Consent management framework implementation
- Data breach notification procedures
- Privacy Impact Assessments (PIA)
- Integration with ISO 27001, SOC 2, and GDPR frameworks

Why Intcom is Uniquely Positioned:
- Already credentialled in DPDP compliance delivery
- Strong cybersecurity partner stack (Microsoft, Palo Alto, Sophos, Forcepoint) covers all
  technical control requirements
- Experience across BFSI and Healthcare — sectors with highest DPDP compliance urgency

Every Indian enterprise must comply — creating an urgent pipeline where Intcom is already
credentialled. This is a first-mover opportunity in the compliance market.

Source: intcomsystems.com/solutions"""
    },
    {
        "id": "copilot_ai",
        "topic": "Microsoft 365 Copilot & AI Strategy",
        "text": """Microsoft 365 Copilot — AI-powered productivity platform deployed by Intcom Systems:

What is Microsoft 365 Copilot?
- Copilot is Microsoft's AI assistant embedded across the M365 suite (Word, Excel, PowerPoint,
  Teams, Outlook, etc.)
- It uses large language models (LLMs) backed by OpenAI GPT-4 integrated with your organisation's
  data via Microsoft Graph

Intcom's M365 Copilot Services:
1. Copilot Readiness Assessment — evaluating M365 licensing, data governance, and security posture
2. Licence Acquisition — Copilot add-on licensing and volume procurement
3. Deployment & Configuration — tenant-level setup, data boundaries, Copilot Studio configuration
4. Change Management — employee training, adoption programmes, usage metrics
5. Governance — AI usage policies, sensitivity labels, data loss prevention rules
6. Ongoing Optimisation — measuring Copilot ROI and expanding use cases

Key Use Cases Intcom Enables:
- Automated meeting summaries in Teams
- AI-generated first drafts in Word and PowerPoint
- Excel data analysis with natural language
- Outlook email summarisation and smart replies
- AI-powered search across SharePoint and OneDrive

Intcom sells M365 Copilot to enterprise clients as part of their Modern Workplace practice.

Source: intcomsystems.com/solutions"""
    },
    {
        "id": "contact_career",
        "topic": "Contact & Careers",
        "text": """Intcom Systems Contact Information:

Headquarters: Kanakia Wall Street, B Wing, 805A, Andheri - Kurla Road, Chakala,
              Andheri East, Mumbai, Maharashtra 400093, India
Email: sales@intcomsystems.com
Phone: +91 9987034227
Website: intcomsystems.com
LinkedIn: Intcom Systems

Sales Enquiries: Book a free IT consultation at intcomsystems.com/contact

---

Intcom Systems Careers:

Work Culture:
- 5-day work week with remote work flexibility
- Inclusive and diverse workplace with merit-based progression
- Leave policy: standard paid leave + special leave (marriage, paternity, bereavement, personal)
- Employee referral programme with rewards
- Team events, festivals, and milestone celebrations
- Financial support for upskilling and professional development
- Medical and accidental insurance coverage
- Wellness programmes and anti-sexual harassment policies

Growth & Development:
- Continuous learning culture with knowledge-sharing programmes
- Career growth based purely on merit and contribution
- Collaboration-first culture where every voice matters
- Investment in certifications and technology training

Current Open Roles (as of Dec 2026):
- Business Development Managers (multiple)
- Inside Sales Specialists
- Sales Operations Specialists
- Account Managers (multiple)

Source: intcomsystems.com/career"""
    },
    {
        "id": "track_record",
        "topic": "Track Record & Experience",
        "text": """Intcom Systems — 28 Years of Proven Excellence:

Key Statistics:
- 28+ years of continuous operation (established ~1998)
- 500+ satisfied enterprise customers across India
- 100% successful deployment record — no failed implementations
- Offices: Mumbai, Maharashtra (headquarters)

What Makes Intcom Different:
1. Multi-vendor Expertise: Unlike single-vendor resellers, Intcom integrates Microsoft, Adobe,
   Palo Alto, Sophos, Checkpoint, and Fortinet into unified solutions
2. Full Lifecycle: From strategy and design through implementation to managed services
3. Compliance Depth: ISO 27001, SOC 2, GDPR, and India's DPDP Act expertise
4. Sector Knowledge: Deep experience in BFSI, Healthcare, Media, and Logistics
5. Local Presence: Mumbai-based team with pan-India delivery capability

Solution Pillars:
- Cloud Solutions: Azure strategy, migration, and managed cloud services
- Modern Workplace: M365, Copilot AI, Teams, and licensing optimisation
- Cybersecurity: Zero Trust, endpoint, email, and DPDP compliance
- Creative Solutions: Adobe Creative Cloud, Firefly AI, and document management

Intcom does not just implement technology — they power what is next for enterprises ready to lead.

Source: intcomsystems.com/about-who-is-intcom-systems"""
    },
    {
        "id": "strategic_gaps_opportunities",
        "topic": "Strategic Growth Opportunities & Gaps",
        "text": """Intcom Systems Strategic Growth Analysis (COO Proposal — Dec 2026):

Current Sales Infrastructure:
- Phone: +91 9987034227 (business hours only)
- Email: sales@intcomsystems.com
- Contact form on website (name, email, phone, message)
- LinkedIn presence
- 6 open sales roles (Business Development, Inside Sales, Sales Operations, Account Management)

Identified Gaps:
1. No live chat or AI chatbot on intcomsystems.com — after-hours leads are lost
2. No ROI calculators or self-assessment tools for prospects
3. No case studies showing real client ROI numbers publicly
4. No pricing page or instant licensing quote capability
5. No self-service portal for smaller enterprise buyers
6. No blog, webinar, whitepaper, or thought leadership content programme
7. No proprietary assessment tools (Azure Readiness, DPDP Scorecard)
8. Sells M365 Copilot and Adobe Firefly AI to clients but hasn't deployed internally

Growth Opportunities:
1. AI Sales Engine: 24/7 chatbot on website, ROI calculators, AI voice agent for outreach
2. Automated Renewal Engine: Monitor M365/Adobe licence expiry, auto cross-sell sequences
3. Proprietary IP Tools: Azure Readiness Assessment, DPDP Compliance Scorecard
4. Vertical Specialisation: Own BFSI and Healthcare verticals deeply
5. Partner Expansion: AWS, Google Cloud, ServiceNow for multi-cloud enterprise mandates
6. Thought Leadership: Content programme for CIO audience (blog, webinars, whitepapers)

Target: 100% revenue growth in 12 months via AI-powered sales + proprietary IP + vertical GTM.

Source: Intcom Systems COO Strategic Growth Proposal (internal analysis)"""
    },
    {
        "id": "managed_services",
        "topic": "Managed Services",
        "text": """Intcom Systems Managed Services — ongoing support and operations:

1. Azure Managed Services (Azure MSP Partner)
   - Continuous monitoring, maintenance, and optimisation of Azure environments
   - 24/7 helpdesk and infrastructure support
   - Proactive performance management and cost governance
   - Patch management and compliance monitoring

2. Managed Security Services (MSSP)
   - 24/7 threat monitoring and detection
   - Incident response and forensic investigation
   - Security operations center (SOC) support
   - Monthly security posture reports

3. Microsoft 365 Managed Services
   - Ongoing administration of M365 tenants
   - User provisioning, licence management, support desk
   - M365 Copilot usage monitoring and optimisation

4. Endpoint Managed Detection & Response (MDR)
   - Continuous endpoint monitoring via Sophos MDR or Microsoft Sentinel
   - Automated threat containment and response
   - Monthly threat intelligence reports

Intcom's managed services model allows enterprises to outsource day-to-day IT and security
operations while focusing on core business activities. The 100% deployment success rate extends
to managed services engagements.

Source: intcomsystems.com/services"""
    },
]
