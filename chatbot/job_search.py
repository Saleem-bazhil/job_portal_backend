import json
from datetime import datetime

class SmartJobSearch:
    def __init__(self):
        self.jobs = self._load_smart_jobs()
        self.search_history = []
    
    def _load_smart_jobs(self):
        """Load comprehensive job dataset"""
        return [
            {
                "id": 1,
                "title": "Senior Python Developer",
                "company": "TechInnovate Inc.",
                "location": "New York, NY",
                "skills": ["Python", "Django", "Flask", "PostgreSQL", "AWS", "Docker"],
                "description": "Join our core platform team to build scalable backend systems and APIs. Work with modern Python frameworks and cloud technologies.",
                "type": "Full-time",
                "salary": "$120,000 - $150,000",
                "experience": "3-5 years",
                "posted_date": "2024-01-15",
                "category": "developer",
                "remote": False,
                "urgency": "high",
                "tags": ["python", "backend", "api", "cloud"]
            },
            {
                "id": 2,
                "title": "Frontend React Engineer",
                "company": "DigitalSolutions LLC",
                "location": "San Francisco, CA",
                "skills": ["JavaScript", "React", "TypeScript", "Redux", "Node.js", "CSS3"],
                "description": "Build beautiful, responsive user interfaces for our SaaS platform. Focus on performance and user experience.",
                "type": "Full-time",
                "salary": "$110,000 - $140,000",
                "experience": "2-4 years",
                "posted_date": "2024-01-14",
                "category": "developer",
                "remote": True,
                "urgency": "medium",
                "tags": ["react", "frontend", "javascript", "typescript"]
            },
            {
                "id": 3,
                "title": "Machine Learning Engineer",
                "company": "AIPioneers Corp",
                "location": "Remote",
                "skills": ["Python", "PyTorch", "TensorFlow", "MLOps", "SQL", "AWS SageMaker"],
                "description": "Develop and deploy machine learning models for real-world applications. Work on cutting-edge AI solutions.",
                "type": "Full-time",
                "salary": "$130,000 - $170,000",
                "experience": "3-6 years",
                "posted_date": "2024-01-13",
                "category": "data_science",
                "remote": True,
                "urgency": "high",
                "tags": ["machine learning", "ai", "python", "mlops"]
            },
            {
                "id": 4,
                "title": "DevOps Cloud Engineer",
                "company": "CloudMasters Inc.",
                "location": "Austin, TX",
                "skills": ["AWS", "Docker", "Kubernetes", "Terraform", "Python", "Jenkins"],
                "description": "Manage and optimize our cloud infrastructure and CI/CD pipelines. Ensure system reliability and scalability.",
                "type": "Full-time",
                "salary": "$115,000 - $145,000",
                "experience": "3-5 years",
                "posted_date": "2024-01-12",
                "category": "engineer",
                "remote": True,
                "urgency": "medium",
                "tags": ["devops", "aws", "docker", "kubernetes"]
            },
            {
                "id": 5,
                "title": "Full Stack Developer",
                "company": "StartupGrid",
                "location": "Remote",
                "skills": ["JavaScript", "Python", "React", "Node.js", "MongoDB", "AWS"],
                "description": "Work on both frontend and backend development for our growing startup platform.",
                "type": "Full-time",
                "salary": "$95,000 - $125,000",
                "experience": "2-4 years",
                "posted_date": "2024-01-10",
                "category": "developer",
                "remote": True,
                "urgency": "high",
                "tags": ["full stack", "javascript", "python", "react"]
            },
            {
                "id": 6,
                "title": "Data Scientist",
                "company": "DataDriven Analytics",
                "location": "Boston, MA",
                "skills": ["Python", "SQL", "Machine Learning", "Statistics", "Tableau", "Spark"],
                "description": "Analyze complex datasets to derive business insights and build predictive models.",
                "type": "Full-time",
                "salary": "$105,000 - $135,000",
                "experience": "2-4 years",
                "posted_date": "2024-01-11",
                "category": "data_science",
                "remote": False,
                "urgency": "medium",
                "tags": ["data science", "python", "machine learning", "analytics"]
            }
        ]
    
    def smart_search(self, query_entities, user_profile=None):
        """Intelligent job search with semantic matching"""
        results = self.jobs.copy()
        search_filters = {}
        
        # Extract search criteria from entities
        if query_entities.get("role"):
            search_filters["role"] = query_entities["role"][0]
        
        if query_entities.get("skills"):
            search_filters["skills"] = query_entities["skills"]
        
        if query_entities.get("location"):
            search_filters["location"] = query_entities["location"][0]
        
        if query_entities.get("work_mode"):
            search_filters["remote"] = "remote" in query_entities["work_mode"]
        
        # Apply filters
        if "role" in search_filters:
            role = search_filters["role"].lower()
            results = [job for job in results if any(role_term in job["title"].lower() for role_term in role.split())]
        
        if "skills" in search_filters:
            skills = [skill.lower() for skill in search_filters["skills"]]
            results = [job for job in results if 
                      any(skill in [s.lower() for s in job["skills"]] for skill in skills)]
        
        if "location" in search_filters:
            location = search_filters["location"].lower()
            results = [job for job in results if location in job["location"].lower()]
        
        if "remote" in search_filters:
            results = [job for job in results if job["remote"] == search_filters["remote"]]
        
        # Score and rank results
        scored_results = []
        for job in results:
            score = self._calculate_job_score(job, query_entities, user_profile)
            scored_results.append((job, score))
        
        # Sort by score
        scored_results.sort(key=lambda x: x[1], reverse=True)
        final_results = [job for job, score in scored_results]
        
        # Store search in history
        self.search_history.append({
            "query": query_entities,
            "results_count": len(final_results),
            "timestamp": datetime.now().isoformat()
        })
        
        return final_results
    
    def _calculate_job_score(self, job, query_entities, user_profile):
        """Calculate relevance score for job matching"""
        score = 0
        
        # Role matching
        if query_entities.get("role"):
            role_terms = query_entities["role"][0].lower().split()
            for term in role_terms:
                if term in job["title"].lower():
                    score += 3
        
        # Skills matching
        if query_entities.get("skills"):
            query_skills = [skill.lower() for skill in query_entities["skills"]]
            job_skills = [skill.lower() for skill in job["skills"]]
            matching_skills = len(set(query_skills) & set(job_skills))
            score += matching_skills * 2
        
        # Location matching
        if query_entities.get("location"):
            location = query_entities["location"][0].lower()
            if location in job["location"].lower():
                score += 2
        
        # Remote work preference
        if query_entities.get("work_mode"):
            if "remote" in query_entities["work_mode"] and job["remote"]:
                score += 2
        
        # Urgency bonus
        if job["urgency"] == "high":
            score += 1
        
        return score
    
    def format_job_results(self, jobs, query_entities=None):
        """Format job results with intelligent insights"""
        if not jobs:
            suggestions = self._get_search_suggestions(query_entities)
            return f"❌ No exact matches found.{suggestions}\n\n💡 Try broadening your search or ask me for career advice!"
        
        response = f"🎯 Found {len(jobs)} matching job(s):\n\n"
        
        for i, job in enumerate(jobs[:5], 1):  # Show top 5 results
            remote_indicator = "🏠 Remote" if job["remote"] else "🏢 On-site"
            urgency_indicator = "🔥 " if job["urgency"] == "high" else "⚡ " if job["urgency"] == "medium" else "📌 "
            
            response += f"{urgency_indicator}#{i} {job['title']} at {job['company']}\n"
            response += f"   📍 {job['location']} | {remote_indicator}\n"
            response += f"   💼 {job['type']} | 💰 {job['salary']}\n"
            response += f"   🎯 Skills: {', '.join(job['skills'][:4])}\n"
            response += f"   📝 {job['description']}\n"
            response += f"   ⏳ Experience: {job['experience']}\n"
            response += "   " + "─" * 25 + "\n\n"
        
        if len(jobs) > 5:
            response += f"💡 Showing top 5 of {len(jobs)} results. Refine your search for more specific matches!\n\n"
        
        response += "🔍 **Next steps**:\n"
        response += "• Ask about specific roles or skills\n"
        response += "• Request career advice\n"
        response += "• Get application tips\n"
        response += "• Search with different criteria"
        
        return response
    
    def _get_search_suggestions(self, query_entities):
        """Provide intelligent search suggestions"""
        if not query_entities:
            return ""
        
        suggestions = []
        
        if query_entities.get("role") and len(query_entities["role"]) > 0:
            role = query_entities["role"][0]
            if "senior" in role.lower():
                suggestions.append("try 'mid-level' or remove experience level")
            elif "developer" in role.lower():
                suggestions.append("try 'engineer' or specific tech stacks")
        
        if query_entities.get("skills") and len(query_entities["skills"]) > 3:
            suggestions.append("try focusing on 2-3 key skills")
        
        if query_entities.get("location") and "remote" not in [loc.lower() for loc in query_entities.get("location", [])]:
            suggestions.append("consider adding 'remote' to location")
        
        if suggestions:
            return f" Suggestions: {', '.join(suggestions)}."
        return ""