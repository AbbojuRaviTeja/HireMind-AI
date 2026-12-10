"""Curated ATS/resume best-practice knowledge base. Chunked for embedding + retrieval.

Written from general recruiting/ATS-parsing knowledge, not sourced from a proprietary dataset.
Each entry is retrieved by semantic similarity and fed to the scoring LLM as grounding context.

Categories: formatting/contact/summary/experience/education/skills/projects/open_source/keywords/
common_mistakes (general), job_description_tailoring, role_<name> (the five selectable roles are
also fetched by exact category; the rest are found by meaning), industry_<name>, career_stage.

After editing, re-embed with: venv/Scripts/python -m app.scripts.ingest_knowledge_base
(upserts by id; renamed or deleted ids must be removed from Pinecone by hand).
"""

KB_DOCUMENTS = [
    {
        "id": "fmt-001",
        "category": "formatting",
        "text": (
            "ATS parsers read resumes as a linear stream of text extracted from the file, not as a "
            "visual layout. Multi-column layouts, text boxes, tables, and headers/footers often get "
            "scrambled or dropped entirely during parsing, which can silently remove entire sections "
            "(like contact info or work history) from what the ATS actually sees. A single-column, "
            "linear layout with standard section headings parses most reliably."
        ),
    },
    {
        "id": "fmt-002",
        "category": "formatting",
        "text": (
            "Use standard, recognizable section headings such as 'Experience', 'Education', and "
            "'Skills' rather than creative alternatives like 'My Journey' or 'What I Bring'. Many ATS "
            "systems match section content to specific fields (job history, degrees, skills) by "
            "recognizing these conventional headings; unconventional headings can cause a section's "
            "content to be misclassified or ignored."
        ),
    },
    {
        "id": "fmt-003",
        "category": "formatting",
        "text": (
            "Scanned or image-based PDFs (a photo or scan of a printed resume) contain no extractable "
            "text at all, so an ATS sees a blank document. Always export resumes as text-based PDFs "
            "(from a word processor, not a scan) or as .docx files to guarantee the content is machine "
            "readable."
        ),
    },
    {
        "id": "fmt-004",
        "category": "formatting",
        "text": (
            "Ideal resume length is one page for early-career candidates (0-5 years of experience) and "
            "up to two pages for more senior candidates with extensive relevant history. Excessively "
            "short resumes (under ~150 words) usually lack the detail needed to demonstrate impact; "
            "excessively long resumes (over ~1200 words) dilute the strongest points and increase the "
            "chance a recruiter skims past key achievements."
        ),
    },
    {
        "id": "contact-001",
        "category": "contact",
        "text": (
            "A complete contact block at the top of the resume should include, at minimum, a full name, "
            "email address, and phone number. Adding a LinkedIn URL and a GitHub or portfolio link "
            "(especially for technical or design roles) gives reviewers a fast way to verify claims and "
            "see additional work. Missing contact fields are one of the most common reasons a "
            "qualified candidate never gets contacted."
        ),
    },
    {
        "id": "summary-001",
        "category": "summary",
        "text": (
            "A professional summary at the top of the resume should be 2-3 sentences (roughly 15-60 "
            "words) that state the candidate's role/experience level, core specialty, and one or two "
            "standout strengths or achievements, tailored toward the target role. It should not "
            "restate the objective ('seeking a challenging position') but instead pitch what the "
            "candidate offers, functioning as a 5-second elevator pitch for a busy reviewer."
        ),
    },
    {
        "id": "summary-002",
        "category": "summary",
        "text": (
            "Avoid a summary that is purely a list of adjectives ('hardworking, detail-oriented team "
            "player') with no concrete evidence. A strong summary anchors each claim to something "
            "specific: years of experience, domain, technologies, or a quantified outcome, so it reads "
            "as a factual pitch rather than generic self-description."
        ),
    },
    {
        "id": "exp-001",
        "category": "experience",
        "text": (
            "Every work experience bullet point should start with a strong past-tense action verb "
            "(Built, Led, Reduced, Launched, Optimized, Negotiated) rather than a passive phrase like "
            "'Responsible for' or 'Worked on'. Action verbs immediately signal ownership and make the "
            "bullet scannable; passive phrasing buries the candidate's actual contribution."
        ),
    },
    {
        "id": "exp-002",
        "category": "experience",
        "text": (
            "Quantify achievements wherever possible: percentages, dollar amounts, time saved, users "
            "impacted, or team size. 'Reduced page load time by 35%' is dramatically more persuasive "
            "and ATS/recruiter-friendly than 'Improved page load time'. Aim for at least half of "
            "experience bullets to include a concrete number; bullets with zero quantification read as "
            "vague and are harder for a reviewer to weigh against other candidates."
        ),
    },
    {
        "id": "exp-003",
        "category": "experience",
        "text": (
            "Each experience bullet should follow a result-oriented structure: what was done, how (the "
            "method/tool), and what the measurable outcome was. A bullet that only describes a task "
            "('Wrote unit tests') is weaker than one that ties the task to an outcome ('Wrote unit "
            "tests that raised code coverage from 40% to 85%, cutting production bugs by a third')."
        ),
    },
    {
        "id": "edu-001",
        "category": "education",
        "text": (
            "The education section should list degree name (e.g. Bachelor of Science in Computer "
            "Science), institution name, and graduation year in a consistent, parseable format. "
            "Missing the degree name or the year is a common reason an ATS or recruiter can't confirm "
            "a candidate meets a role's minimum education requirement, even if the candidate does."
        ),
    },
    {
        "id": "skills-001",
        "category": "skills",
        "text": (
            "A dedicated skills section listing 8-15 relevant, specific skills (not vague soft skills "
            "alone) gives both ATS keyword matching and human reviewers a fast scan point. Skills "
            "should be comma- or line-separated rather than embedded only in prose, since ATS keyword "
            "extraction is more reliable against a clearly delimited list."
        ),
    },
    {
        "id": "skills-002",
        "category": "skills",
        "text": (
            "Avoid keyword-stuffing a skills section with terms the candidate cannot speak to in an "
            "interview. It is better to list fewer skills that are genuinely demonstrated elsewhere in "
            "the resume (in experience or projects) than to pad the list purely to match a job "
            "description, since interviewers commonly probe listed skills directly."
        ),
    },
    {
        "id": "proj-001",
        "category": "projects",
        "text": (
            "A projects section is especially valuable for early-career candidates or anyone changing "
            "fields, since it demonstrates hands-on ability independent of formal work history. Each "
            "project entry should include what was built, the technologies used, and a link (GitHub "
            "repo or live demo) so a reviewer can verify the work directly."
        ),
    },
    {
        "id": "oss-001",
        "category": "open_source",
        "text": (
            "Open-source contributions, certifications, and publications are optional but high-signal "
            "additions, particularly for technical roles: they demonstrate initiative and skills "
            "beyond what a job required. List the specific contribution or credential, not just the "
            "name of the organization or platform, so its relevance is clear at a glance."
        ),
    },
    {
        "id": "kw-001",
        "category": "keywords",
        "text": (
            "ATS keyword matching typically looks for exact or near-exact terms from the job "
            "description appearing in the resume, including both the spelled-out form and common "
            "acronyms (e.g. both 'Search Engine Optimization' and 'SEO'). When a resume is missing a "
            "keyword that is core to the role, and the candidate genuinely has that experience, adding "
            "it explicitly (rather than only implying it) meaningfully improves match rate."
        ),
    },
    {
        "id": "kw-002",
        "category": "keywords",
        "text": (
            "Tailoring a resume to a specific job description by mirroring its key terminology (without "
            "fabricating experience) is one of the highest-leverage ATS optimizations available, since "
            "many ATS platforms rank candidates partly by keyword overlap with the posting. Generic, "
            "one-size-fits-all resumes systematically score lower against role-specific postings."
        ),
    },
    {
        "id": "role-swe-001",
        "category": "role_software-engineer",
        "text": (
            "Strong software engineer resumes typically show a mix of language/framework fluency "
            "(e.g. JavaScript, Python, React, Node.js), system-level concepts (REST APIs, databases, "
            "CI/CD, cloud infrastructure), and evidence of engineering judgment (debugging, code "
            "review, performance optimization) rather than just a list of technologies with no context "
            "for how they were applied."
        ),
    },
    {
        "id": "role-pm-001",
        "category": "role_product-manager",
        "text": (
            "Strong product manager resumes emphasize outcomes over activities: metrics moved (adoption, "
            "retention, revenue), prioritization frameworks used, and cross-functional leadership "
            "evidence, rather than simply listing that the candidate 'managed a roadmap' without stating "
            "what changed as a result."
        ),
    },
    {
        "id": "role-ds-001",
        "category": "role_data-scientist",
        "text": (
            "Strong data scientist resumes pair technical tooling (Python, SQL, machine learning "
            "frameworks, statistics) with the business or product impact of the analysis (e.g. a model "
            "that improved prediction accuracy, or an experiment that changed a product decision), "
            "since technical skill alone doesn't demonstrate applied value."
        ),
    },
    {
        "id": "role-designer-001",
        "category": "role_designer",
        "text": (
            "Strong designer resumes highlight the design process (research, wireframing, prototyping, "
            "usability testing) and outcomes (usability improvements, adoption of a new design system) "
            "alongside tool fluency (Figma, prototyping tools), and typically point to a portfolio link "
            "since visual work is hard to evaluate from text alone."
        ),
    },
    {
        "id": "role-marketing-001",
        "category": "role_marketing",
        "text": (
            "Strong marketing resumes quantify campaign impact (conversion rate, reach, ROI, lead "
            "volume) and name specific channels/tools used (SEO, paid social, email automation, "
            "analytics platforms) rather than describing marketing activities in purely qualitative "
            "terms."
        ),
    },
    {
        "id": "mistake-001",
        "category": "common_mistakes",
        "text": (
            "Common resume mistakes that reduce ATS and recruiter scores: missing or incomplete contact "
            "information, no professional summary, experience bullets that describe duties instead of "
            "achievements, unexplained employment gaps with no context, inconsistent date formatting, "
            "and resumes that are either far too sparse or far too long for the candidate's experience "
            "level."
        ),
    },
    # ---- Job-description tailoring -------------------------------------------------------------
    {
        "id": "jd-001",
        "category": "job_description_tailoring",
        "text": (
            "Mirror the job description's own wording where it is true. ATS keyword matching and "
            "recruiter skims both look for the exact terms in the posting, so 'REST APIs', 'CI/CD' or "
            "'stakeholder management' should appear in the resume as written in the posting, not only as "
            "a paraphrase. Only use terms that describe work the candidate has actually done."
        ),
    },
    {
        "id": "jd-002",
        "category": "job_description_tailoring",
        "text": (
            "Treat the posting's required skills as the priority list. Requirements under headings such "
            "as 'Requirements', 'Must have' or 'Minimum qualifications', and phrases like '5+ years of', "
            "are screening criteria; 'Preferred', 'Nice to have' and 'Bonus' items are tie-breakers. "
            "Make sure every required item is visible in the summary, skills section or a recent role "
            "before spending space on the preferred ones."
        ),
    },
    {
        "id": "jd-003",
        "category": "job_description_tailoring",
        "text": (
            "A keyword listed only in a skills section is weaker evidence than a keyword used inside an "
            "experience or project bullet that shows what was built and with what result. Where the "
            "posting asks for a skill, add it to a bullet with context (what, how, outcome) as well as "
            "to the skills list. Listing skills the candidate cannot discuss in an interview backfires "
            "at the screening call."
        ),
    },
    {
        "id": "jd-004",
        "category": "job_description_tailoring",
        "text": (
            "Align the headline and seniority signals with the posting. If the role is a 'Backend "
            "Engineer' and the resume's headline says 'Full Stack Developer', say which backend work was "
            "done. Match scope as well: a posting that asks for ownership, mentoring or system design "
            "expects bullets showing those, while an entry-level posting expects projects, internships "
            "and fundamentals."
        ),
    },
    {
        "id": "jd-005",
        "category": "job_description_tailoring",
        "text": (
            "Do not stuff keywords. Repeating a skill dozens of times, hiding white text, or pasting the "
            "whole job description into the resume is detected by modern ATS tools and is obvious to a "
            "human reviewer. One or two natural mentions in context, plus an accurate skills list, is "
            "enough. When a required skill is missing, the honest options are to point to the closest "
            "real experience, or to add a short project or course that demonstrates it."
        ),
    },
    # ---- More guidance for the five selectable roles -------------------------------------------
    {
        "id": "role-swe-002",
        "category": "role_software-engineer",
        "text": (
            "Software engineer bullets are strongest when they state the problem, the technical choice "
            "and the measurable result: 'Reduced API p95 latency from 800ms to 250ms by adding Redis "
            "caching and query indexes'. Include scale where known (users, requests per second, data "
            "size), testing and deployment practice, and links to GitHub or deployed projects. For "
            "projects, name the stack and what was hard, not just what the app does."
        ),
    },
    {
        "id": "role-pm-002",
        "category": "role_product-manager",
        "text": (
            "Product manager resumes should show the decision chain: the problem found through research "
            "or data, how options were prioritized (RICE, impact vs effort, OKRs), what shipped, and the "
            "result in numbers such as activation, retention, revenue or support tickets avoided. Name "
            "the team size and the stakeholders worked with (engineering, design, sales), and show "
            "go-to-market ownership where relevant, not only delivery management."
        ),
    },
    {
        "id": "role-ds-002",
        "category": "role_data-scientist",
        "text": (
            "Data science bullets should cover the full loop: the question, the data (source and size), "
            "the method (feature engineering, model choice, validation) and the business result, such as "
            "'Built a churn model (AUC 0.86) that targeted retention offers and cut churn by 4%'. Mention "
            "how the work was deployed or consumed, experiment design for A/B tests, and honest "
            "evaluation metrics. Kaggle or notebook-only work is stronger with a clear write-up link."
        ),
    },
    {
        "id": "role-designer-002",
        "category": "role_designer",
        "text": (
            "Designer resumes should link a portfolio near the top with two or three case studies that "
            "each show the problem, role, process and outcome. Bullets should name research methods "
            "(interviews, usability tests, surveys), deliverables (flows, prototypes, design system "
            "components) and results (task success rate, conversion, support requests). Mention "
            "collaboration with engineers and accessibility standards such as WCAG, since both are "
            "common screening criteria."
        ),
    },
    {
        "id": "role-marketing-002",
        "category": "role_marketing",
        "text": (
            "Marketing bullets should connect spend and effort to results: budget managed, channels, "
            "audience, and outcomes such as CAC, conversion rate, pipeline, organic traffic growth or "
            "email list growth over a stated period. Name the tools used (Google Analytics, HubSpot, "
            "Google Ads, SEMrush) and distinguish campaigns the candidate ran from ones they supported. "
            "A portfolio of campaigns, content or case studies strengthens an application."
        ),
    },
    # ---- Other roles (matched by meaning from the job description or resume) -------------------
    {
        "id": "role-backend-001",
        "category": "role_backend",
        "text": (
            "Backend engineer resumes should show API design (REST, GraphQL, gRPC), data modelling and "
            "database choice (PostgreSQL, MySQL, MongoDB, Redis), reliability work (queues, retries, "
            "idempotency, caching), authentication and security basics, testing, and cloud deployment. "
            "Strong bullets state throughput, latency or availability improvements and name the "
            "frameworks (Node.js, Spring Boot, Django, FastAPI) used to get them."
        ),
    },
    {
        "id": "role-frontend-001",
        "category": "role_frontend",
        "text": (
            "Frontend engineer resumes should show framework depth (React, Next.js, Vue, Angular), "
            "TypeScript, state management, responsive and accessible UI, performance work (Core Web "
            "Vitals, bundle size, lazy loading), and testing (Jest, Cypress, Playwright). Link live "
            "projects or a portfolio, and give outcomes such as faster load time or higher conversion "
            "rather than only listing components built."
        ),
    },
    {
        "id": "role-devops-001",
        "category": "role_devops",
        "text": (
            "DevOps, SRE and platform resumes should show infrastructure as code (Terraform, Ansible), "
            "containers and orchestration (Docker, Kubernetes), CI/CD pipelines (GitHub Actions, "
            "Jenkins), monitoring and alerting (Prometheus, Grafana), and incident handling. Strong "
            "bullets quantify deployment frequency, lead time, uptime, cost savings or mean time to "
            "recovery, and name the cloud platform (AWS, Azure, GCP) used."
        ),
    },
    {
        "id": "role-mobile-001",
        "category": "role_mobile",
        "text": (
            "Mobile developer resumes should name the platforms and stacks (Kotlin, Swift, React Native, "
            "Flutter), architecture patterns (MVVM, clean architecture), app store releases with "
            "download or rating figures, offline support, push notifications, performance and crash-rate "
            "improvements, and CI for mobile builds. Link published apps or store pages, since they are "
            "direct evidence."
        ),
    },
    {
        "id": "role-qa-001",
        "category": "role_qa",
        "text": (
            "QA and test engineer resumes should separate manual from automated testing and name the "
            "tools (Selenium, Cypress, Playwright, Postman, JMeter), the test strategy (regression, "
            "integration, performance, API testing), and the outcome: coverage reached, escaped defects "
            "reduced, regression time cut. Mention CI integration, bug tracking (Jira) and collaboration "
            "with developers on test design."
        ),
    },
    {
        "id": "role-ml-001",
        "category": "role_ml-engineer",
        "text": (
            "Machine learning engineer resumes should combine modelling (PyTorch, TensorFlow, "
            "scikit-learn, LLM and RAG work) with production skills: data pipelines, model serving, "
            "monitoring, MLOps tooling, and cost or latency tradeoffs. Strong bullets name the model "
            "and metric, the serving scale, and the product result, not only experiments in notebooks."
        ),
    },
    {
        "id": "role-analyst-001",
        "category": "role_data-analyst",
        "text": (
            "Data analyst resumes should show SQL fluency, spreadsheet and BI tools (Excel, Tableau, "
            "Power BI), basic statistics, data cleaning, and storytelling with dashboards. Strong "
            "bullets name the business question, the analysis and the decision it changed, for example "
            "'Found a 12% drop-off at checkout step 3; the fix raised conversion by 3 points'."
        ),
    },
    {
        "id": "role-security-001",
        "category": "role_cybersecurity",
        "text": (
            "Cybersecurity resumes should name the domain (application security, SOC and incident "
            "response, penetration testing, cloud security, GRC), the tools (SIEM platforms, Burp Suite, "
            "Nmap, Wireshark), frameworks and standards (OWASP, NIST, ISO 27001, SOC 2) and "
            "certifications (Security+, CEH, OSCP, CISSP). Bullets should state vulnerabilities found or "
            "fixed, incidents handled and time-to-detect or time-to-respond improvements."
        ),
    },
    {
        "id": "role-projectmgr-001",
        "category": "role_project-manager",
        "text": (
            "Project and program manager resumes should state scope, budget, team size and timeline for "
            "each project, the methodology (Agile, Scrum, Waterfall, PMP practices), risk and "
            "stakeholder management, and the result: delivered on time, under budget, or ahead of "
            "plan. Name the tools (Jira, MS Project, Asana) and certifications (PMP, CSM, PRINCE2) "
            "that are relevant."
        ),
    },
    {
        "id": "role-ba-001",
        "category": "role_business-analyst",
        "text": (
            "Business analyst resumes should show requirements gathering, user stories and acceptance "
            "criteria, process mapping, stakeholder workshops, SQL and reporting, and tools such as Jira "
            "and Confluence. Strong bullets quantify the improvement that came from the analysis, such "
            "as processing time saved, errors reduced or cost avoided."
        ),
    },
    {
        "id": "role-sales-001",
        "category": "role_sales",
        "text": (
            "Sales resumes should lead with numbers: quota attainment as a percentage, revenue closed, "
            "deal size, pipeline generated, and rank among peers. Name the segment (SMB, enterprise), "
            "the motion (inbound, outbound, account management), the CRM used (Salesforce, HubSpot) "
            "and the sales methodology. Vague duties such as 'responsible for client relationships' "
            "score poorly without outcomes."
        ),
    },
    {
        "id": "role-hr-001",
        "category": "role_hr",
        "text": (
            "HR and recruiting resumes should quantify hiring volume, time to fill, offer acceptance "
            "rate, retention or engagement improvements, and the systems used (ATS platforms, HRIS, "
            "payroll tools). Name the functions covered (talent acquisition, onboarding, employee "
            "relations, compensation) and compliance knowledge such as labour law relevant to the region."
        ),
    },
    {
        "id": "role-finance-001",
        "category": "role_finance",
        "text": (
            "Finance and accounting resumes should name the function (FP&A, accounts payable and "
            "receivable, audit, tax, treasury), tools (Excel including pivot tables and financial "
            "models, SAP, Tally, QuickBooks), standards (GAAP, IFRS, Ind AS) and certifications (CA, "
            "CPA, CFA, ACCA). Strong bullets quantify the amounts handled, accuracy or closing-time "
            "improvements, and savings found."
        ),
    },
    {
        "id": "role-cs-001",
        "category": "role_customer-success",
        "text": (
            "Customer success and support resumes should show retention, churn reduction, NPS or CSAT "
            "movement, ticket volume and resolution time, onboarding outcomes and upsell or expansion "
            "revenue. Name the tools (Zendesk, Intercom, Salesforce, Gainsight) and the type of "
            "customers handled, for example enterprise accounts or high-volume consumer support."
        ),
    },
    # ---- Industries ----------------------------------------------------------------------------
    {
        "id": "ind-finance-001",
        "category": "industry_finance",
        "text": (
            "Banking, fintech and financial-services resumes should show regulatory and risk awareness "
            "(KYC, AML, PCI DSS, audit trails), accuracy and reliability in systems that move money, and "
            "domain vocabulary such as payments, ledgers, trading or credit risk. Employers in this "
            "sector value security practice, data integrity and compliance as much as speed of delivery."
        ),
    },
    {
        "id": "ind-health-001",
        "category": "industry_healthcare",
        "text": (
            "Healthcare and health-tech resumes should show familiarity with patient-data privacy "
            "(HIPAA or local equivalents), clinical or operational workflows, interoperability standards "
            "such as HL7 and FHIR, and systems such as EHR platforms. Accuracy, safety and compliance "
            "evidence matters; quantify outcomes like reduced wait time, fewer errors or improved "
            "patient engagement."
        ),
    },
    {
        "id": "ind-ecommerce-001",
        "category": "industry_ecommerce",
        "text": (
            "E-commerce and retail resumes should connect work to conversion, average order value, "
            "cart abandonment, fulfilment speed or inventory accuracy. Technical roles should mention "
            "scale during peak events, search and recommendation work, payment integrations and "
            "performance. Marketing and operations roles should name catalogue, marketplace and "
            "logistics platforms used."
        ),
    },
    {
        "id": "ind-itservices-001",
        "category": "industry_it-services",
        "text": (
            "IT services and consulting resumes should name client domains, project size, the candidate's "
            "role in a delivery team, technologies used, and delivery results such as milestones met or "
            "defects reduced. Mention client-facing communication, support or maintenance ownership, and "
            "certifications (cloud, Scrum, ITIL) that service companies screen for."
        ),
    },
    {
        "id": "ind-startup-001",
        "category": "industry_startup",
        "text": (
            "Startup resumes should show breadth, ownership and speed: features shipped end to end, "
            "tools chosen, tasks done outside the job title, and results at small scale such as users "
            "gained, revenue grown or time-to-launch. Employers want evidence of working with "
            "ambiguity, so show initiative and the outcomes of it, not only the title held."
        ),
    },
    {
        "id": "ind-education-001",
        "category": "industry_education",
        "text": (
            "Education and ed-tech resumes should show learning outcomes, learner or student numbers, "
            "curriculum or content created, platform tools used (LMS systems, assessment tools) and "
            "engagement or completion rate improvements. Teaching roles should list subjects, levels "
            "and certifications; ed-tech product and engineering roles should show learner-facing impact."
        ),
    },
    {
        "id": "ind-public-001",
        "category": "industry_public-sector",
        "text": (
            "Public-sector and non-profit resumes should show compliance with procedures, budget and "
            "grant management, programme outcomes for communities served, reporting, and stakeholder "
            "coordination. These applications are often screened against a listed criteria set, so "
            "address each stated criterion explicitly and use formal, precise language."
        ),
    },
    # ---- Career stage --------------------------------------------------------------------------
    {
        "id": "stage-fresher-001",
        "category": "career_stage",
        "text": (
            "Freshers and students without full-time experience should lead with education, projects, "
            "internships, certifications and hackathons or competitions. Each project needs the stack, "
            "what the candidate personally built, and a result or link. Include coursework only where "
            "it is relevant, keep to one page, and put the strongest project above the education "
            "section when the grade is not the strongest point."
        ),
    },
    {
        "id": "stage-switch-001",
        "category": "career_stage",
        "text": (
            "Career changers should open with a summary that states the target field and the "
            "transferable strengths behind the move, then show relevant skills, courses, projects or "
            "volunteer work for the new field ahead of unrelated history. Translate past achievements "
            "into the new field's language, such as analysis, leadership or customer outcomes, and keep "
            "the earlier career brief rather than hiding it."
        ),
    },
    {
        "id": "stage-senior-001",
        "category": "career_stage",
        "text": (
            "Senior and leadership resumes should show scope and influence: team sizes led, budgets "
            "owned, strategy set, systems or products owned end to end, hiring and mentoring, and "
            "business results at company level. Keep older roles short, group early experience into a "
            "single line, and prefer a one- or two-page resume built around the last ten to fifteen "
            "years."
        ),
    },
]
