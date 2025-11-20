from langchain_google_genai import ChatGoogleGenerativeAI

class AIClient:
    def __init__(self, enabled=True):
        self.enabled = enabled
        if self.enabled:
            self.llm = ChatGoogleGenerativeAI(model="gemini-1.5-pro")

    def generate_career_advice(self, context):
        if not self.enabled:
            return None

        profile = context["profile"]
        matches = context["matches"]
        gaps = context["gaps"]
        progression = context["progression"]

        prompt = f"""
        You are a professional career advisor.
        
        User profile: {profile}
        Matched career roles: {matches}
        Skill gaps: {gaps}
        Progression suggestions: {progression}

        Please give a **personalized career development plan** including:
        - Top recommended roles
        - Missing skills and how to learn them
        - Suggested certifications/resources
        - Salary & growth outlook
        - Next steps for career advancement
        """

        response = self.llm.invoke(prompt)
        return response.content
