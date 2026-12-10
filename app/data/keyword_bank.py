"""Curated ATS keyword banks per target role, used when no job description is supplied."""

ROLE_KEYWORD_BANK = {
    "software-engineer": {
        "high": [
            "JavaScript", "TypeScript", "Python", "Java", "React", "Node.js",
            "REST API", "SQL", "Git", "Docker", "AWS", "CI/CD", "Microservices",
            "Data Structures", "Algorithms", "Unit Testing",
        ],
        "medium": [
            "Kubernetes", "GraphQL", "Redis", "MongoDB", "PostgreSQL", "Agile",
            "System Design", "Object-Oriented Programming", "Cloud Computing",
            "Debugging", "Code Review",
        ],
        "low": ["Linux", "Bash", "Jira", "Scrum", "Performance Optimization"],
    },
    "product-manager": {
        "high": [
            "Product Roadmap", "Stakeholder Management", "User Research",
            "A/B Testing", "Prioritization", "Agile", "Product Strategy",
            "Metrics", "Go-To-Market", "Backlog Management",
        ],
        "medium": [
            "SQL", "Analytics", "Wireframing", "Customer Discovery",
            "Cross-Functional Leadership", "OKRs", "Competitive Analysis",
            "Scrum", "KPIs",
        ],
        "low": ["Figma", "JIRA", "Market Research", "Pricing Strategy"],
    },
    "data-scientist": {
        "high": [
            "Python", "Machine Learning", "SQL", "Statistics", "Pandas",
            "NumPy", "Scikit-learn", "Data Visualization", "A/B Testing",
            "Deep Learning", "Feature Engineering",
        ],
        "medium": [
            "TensorFlow", "PyTorch", "Regression", "Classification",
            "Clustering", "Data Cleaning", "ETL", "Tableau", "R",
            "Model Evaluation",
        ],
        "low": ["Spark", "Big Data", "NLP", "Data Warehousing"],
    },
    "designer": {
        "high": [
            "Figma", "UX Research", "UI Design", "Wireframing", "Prototyping",
            "Design Systems", "Usability Testing", "Interaction Design",
            "Accessibility", "User Personas",
        ],
        "medium": [
            "Adobe XD", "Sketch", "Information Architecture", "Visual Design",
            "Design Thinking", "Responsive Design", "A/B Testing",
        ],
        "low": ["Illustrator", "Photoshop", "Typography", "Branding"],
    },
    "marketing": {
        "high": [
            "SEO", "Content Marketing", "Campaign Management", "Google Analytics",
            "Social Media Marketing", "Email Marketing", "Brand Strategy",
            "Marketing Automation", "Lead Generation", "A/B Testing",
        ],
        "medium": [
            "PPC", "Copywriting", "CRM", "Marketing Funnel", "ROI Analysis",
            "Market Research", "Growth Marketing", "HubSpot",
        ],
        "low": ["Canva", "Influencer Marketing", "Public Relations"],
    },
}

# Used when neither a job description nor a recognized target role is supplied.
GENERIC_KEYWORD_BANK = {
    "high": [
        "Leadership", "Communication", "Problem Solving", "Project Management",
        "Collaboration", "Analytical Skills",
    ],
    "medium": ["Time Management", "Critical Thinking", "Adaptability", "Teamwork"],
    "low": ["Presentation Skills", "Organization"],
}

ACTION_VERBS = [
    "achieved", "built", "created", "delivered", "designed", "developed",
    "drove", "engineered", "established", "executed", "generated", "grew",
    "implemented", "improved", "increased", "initiated", "launched", "led",
    "managed", "optimized", "orchestrated", "pioneered", "reduced", "resolved",
    "scaled", "shipped", "spearheaded", "streamlined", "transformed", "won",
]

# Skills recognised in a pasted job description (beyond the five role banks above).
# Canonical spelling is what the candidate sees in the report.
EXTRA_SKILLS = [
    # languages / frameworks
    "C++", "C#", "Rust", "Kotlin", "Swift", "PHP", "Ruby", "Scala", "Go", "R",
    "HTML", "CSS", "Tailwind CSS", "Next.js", "Angular", "Vue.js", "Redux", "Express.js",
    "Django", "Flask", "FastAPI", "Spring Boot", ".NET", "Ruby on Rails", "React Native", "Flutter",
    # data / infra
    "MySQL", "DynamoDB", "Elasticsearch", "Kafka", "RabbitMQ", "Snowflake", "BigQuery",
    "Airflow", "dbt", "Hadoop", "Power BI", "Excel", "Terraform", "Ansible", "Jenkins",
    "GitHub Actions", "Prometheus", "Grafana", "Nginx", "Azure", "GCP", "Serverless", "Lambda",
    # ai / ml
    "LLM", "Generative AI", "RAG", "LangChain", "Computer Vision", "MLOps", "Hugging Face",
    "OpenCV", "Keras", "XGBoost", "Time Series",
    # engineering practice
    "Test-Driven Development", "Integration Testing", "End-to-End Testing", "Selenium", "Cypress",
    "Jest", "Playwright", "Load Testing", "Observability", "Incident Response", "SRE",
    "Design Patterns", "Distributed Systems", "WebSockets", "OAuth", "JWT", "gRPC", "Mobile Development",
    # security
    "Penetration Testing", "SIEM", "Vulnerability Assessment", "OWASP", "Network Security",
    "ISO 27001", "SOC 2", "Threat Modeling",
    # product / business / marketing / sales
    "Business Analysis", "Requirements Gathering", "User Stories", "Process Improvement",
    "Financial Modeling", "Budgeting", "Forecasting", "Accounts Payable", "GAAP", "Auditing",
    "Salesforce", "Account Management", "Cold Calling", "Pipeline Management", "Negotiation",
    "Customer Success", "Customer Retention", "Onboarding", "Recruitment", "Talent Acquisition",
    "Employee Engagement", "Payroll", "Conversion Rate Optimization", "Google Ads", "Content Strategy",
    "Product Analytics", "Mixpanel", "Amplitude", "Risk Management",
    "Mentoring", "Technical Writing", "Compliance", "HIPAA", "PCI DSS",
]

# Alternative spellings that count as the same skill. Keys must be canonical names that appear
# in a role bank or EXTRA_SKILLS; matching is case-insensitive unless listed in CASE_SENSITIVE_SKILLS.
SKILL_ALIASES = {
    "JavaScript": ["JS", "ECMAScript", "ES6"],
    "TypeScript": ["TS"],
    "Node.js": ["NodeJS", "Node js", "Node"],
    "React": ["React.js", "ReactJS"],
    "Next.js": ["NextJS"],
    "Vue.js": ["Vue", "VueJS"],
    "Express.js": ["Express"],
    "REST API": ["REST APIs", "RESTful", "RESTful API", "RESTful APIs", "REST"],
    "PostgreSQL": ["Postgres"],
    "MongoDB": ["Mongo"],
    "Kubernetes": ["k8s"],
    "CI/CD": ["CI CD", "continuous integration", "continuous delivery", "continuous deployment"],
    "AWS": ["Amazon Web Services"],
    "GCP": ["Google Cloud", "Google Cloud Platform"],
    "Azure": ["Microsoft Azure"],
    "Machine Learning": ["ML"],
    "Deep Learning": ["neural networks", "neural network"],
    "NLP": ["Natural Language Processing"],
    "LLM": ["LLMs", "large language model", "large language models"],
    "Generative AI": ["GenAI", "Gen AI"],
    "Scikit-learn": ["sklearn", "scikit learn"],
    "Object-Oriented Programming": ["OOP", "OOD", "object oriented", "object-oriented"],
    "Data Structures": ["data structure"],
    "Algorithms": ["algorithm"],
    "Unit Testing": ["unit tests", "unit test"],
    "A/B Testing": ["AB testing", "split testing", "A/B tests", "A/B test", "experimentation"],
    "Agile": ["Agile methodologies", "Agile methodology"],
    "Microservices": ["microservice", "micro-services"],
    "Git": ["version control"],
    "UX Research": ["user research", "UX researcher"],
    "UI Design": ["user interface design"],
    "SEO": ["search engine optimization", "search engine optimisation"],
    "PPC": ["pay-per-click", "pay per click"],
    "KPIs": ["KPI"],
    "OKRs": ["OKR"],
    "CRM": ["customer relationship management"],
    "Google Analytics": ["GA4"],
    "Power BI": ["PowerBI"],
    "Tailwind CSS": ["Tailwind"],
    "Spring Boot": ["Spring"],
    ".NET": ["dotnet", "ASP.NET"],
    "Go": ["Golang"],
    "Cloud Computing": ["cloud platforms", "cloud services"],
    "Test-Driven Development": ["TDD"],
    "Mentoring": ["Mentored", "Mentor"],
    "Recruitment": ["Recruiting", "Recruited"],
    "Forecasting": ["Forecast", "Forecasts"],
    "Product Roadmap": ["product roadmaps", "roadmapping"],
    "Stakeholder Management": ["stakeholder engagement", "stakeholder communication"],
    "Cross-Functional Leadership": ["cross-functional teams", "cross functional collaboration"],
    }

# Short names that are also ordinary words or letters: only a case-exact match counts.
CASE_SENSITIVE_SKILLS = {"Go", "R", "TS", "JS", "ML", "Node", "Spring", "Express", "Vue", "OKR", "KPI", "REST"}

# Matching "Go" or "R" inside a pasted job description only counts when the same line also names
# another recognised skill (as in "Python, Go, Java"); otherwise "Go to market" would match.
AMBIGUOUS_JD_SKILLS = {"Go", "R"}

MASTER_SKILLS = sorted(
    {
        kw
        for bank in list(ROLE_KEYWORD_BANK.values()) + [GENERIC_KEYWORD_BANK]
        for importance_list in bank.values()
        for kw in importance_list
    }
    | set(EXTRA_SKILLS)
)
