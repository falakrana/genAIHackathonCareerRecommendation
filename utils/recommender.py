import chromadb
from langchain_google_genai import GoogleGenerativeAIEmbeddings

class CareerRecommender:
    def __init__(self):
        # Small in-memory dataset
        self.jobs = [
            {
                "id": "1",
                "title": "Data Scientist",
                "skills": {"python", "machine learning", "statistics", "sql"},
                "level": "mid",
                "salary": "8-15 LPA",
            },
            {
                "id": "2",
                "title": "Frontend Developer",
                "skills": {"html", "css", "javascript", "react"},
                "level": "entry",
                "salary": "5-10 LPA",
            },
            {
                "id": "3",
                "title": "AI Engineer",
                "skills": {"python", "deep learning", "tensorflow", "pytorch"},
                "level": "senior",
                "salary": "15-25 LPA",
            },
        ]

        # Initialize Gemini embeddings
        self.embeddings = GoogleGenerativeAIEmbeddings(model="models/text-embedding-004")

        # Setup ChromaDB in-memory collection
        self.client = chromadb.Client()
        try:
            self.collection = self.client.create_collection("jobs_collection")
        except Exception:
            self.collection = self.client.get_collection("jobs_collection")

        # Populate only if empty
        if self.collection.count() == 0:
            for job in self.jobs:
                text = f"{job['title']} requires skills {', '.join(job['skills'])}. Level: {job['level']}, Salary: {job['salary']}"
                emb = self.embeddings.embed_query(text)
                self.collection.add(
                    documents=[text],
                    embeddings=[emb],
                    ids=[job["id"]],
                    metadatas=[job]
                )

    def match_roles(self, user_skills, top_k=3):
        query = "Skills: " + ", ".join(user_skills)
        q_emb = self.embeddings.embed_query(query)
        results = self.collection.query(query_embeddings=[q_emb], n_results=top_k)
        matched = [r for r in results["metadatas"][0]]
        return matched

    def compute_skill_gaps(self, user_skills, roles):
        gaps = {}
        for job in roles:
            missing = list(job["skills"] - set(user_skills))
            gaps[job["title"]] = missing
        return gaps

    def build_progression_suggestions(self, exp_years, roles):
        if exp_years <= 2:
            stage = "Entry Level — focus on foundations and internships."
        elif exp_years <= 5:
            stage = "Mid Level — aim for specialization and leadership."
        elif exp_years <= 10:
            stage = "Senior Level — strategic impact, mentoring juniors."
        else:
            stage = "Executive Level — leadership, innovation, entrepreneurship."
        return {job["title"]: stage for job in roles}
