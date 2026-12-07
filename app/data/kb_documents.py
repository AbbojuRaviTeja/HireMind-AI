"""Curated ATS/resume best-practice knowledge base. Chunked for embedding + retrieval.

This is a starter corpus written from general recruiting/ATS-parsing knowledge, not
sourced from a proprietary dataset. Each entry is retrieved by semantic similarity
and fed to the scoring LLM as grounding context.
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
]
