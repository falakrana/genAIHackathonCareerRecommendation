from flask import Flask, render_template, request, redirect, url_for, session
from utils.recommender import CareerRecommender
from utils.ai_client import AIClient

app = Flask(__name__)
app.secret_key = "supersecret"

# Initialize components
recommender = CareerRecommender()
ai_client = AIClient(enabled=True)  # Enable Gemini AI

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/profile", methods=["GET", "POST"])
def profile():
    if request.method == "POST":
        session["profile"] = {
            "name": request.form.get("name"),
            "experience_years": int(request.form.get("experience_years") or 0),
            "skills": [s.strip().lower() for s in (request.form.get("skills") or "").split(",") if s.strip()],
            "career_goals": request.form.get("career_goals") or "",
        }
        return redirect(url_for("skills_assessment"))
    return render_template("profile.html")

@app.route("/skills-assessment", methods=["GET", "POST"])
def skills_assessment():
    if "profile" not in session:
        return redirect(url_for("profile"))
    if request.method == "POST":
        return redirect(url_for("advice"))
    return render_template("skills_assessment.html", profile=session["profile"])

@app.route("/advice")
def advice():
    profile = session.get("profile")
    if not profile:
        return redirect(url_for("profile"))

    matches = recommender.match_roles(profile["skills"], top_k=3)
    gaps = recommender.compute_skill_gaps(profile["skills"], matches)
    progression = recommender.build_progression_suggestions(profile["experience_years"], matches)

    ai_text = ai_client.generate_career_advice(
        {"profile": profile, "matches": matches, "gaps": gaps, "progression": progression}
    )

    return render_template(
        "advice.html",
        profile=profile,
        matches=matches,
        gaps=gaps,
        progression=progression,
        ai_text=ai_text
    )

if __name__ == "__main__":
    app.run(debug=True)
