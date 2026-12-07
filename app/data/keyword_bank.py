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

MASTER_SKILLS = sorted(
    {
        kw
        for bank in list(ROLE_KEYWORD_BANK.values()) + [GENERIC_KEYWORD_BANK]
        for importance_list in bank.values()
        for kw in importance_list
    }
)
