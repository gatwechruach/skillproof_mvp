# SkillProof — Talent Beyond Documents

SkillProof is a hackathon MVP concept for helping displaced talent present skills evidence, practice a task, compare their profile with illustrative roles, and identify next steps.

## Important limitations
- This is a prototype, not a credential verification or certification service.
- The assessment uses a simple keyword-based rubric to demonstrate the workflow. It does not measure full competence.
- Job matches are against sample roles only; they are not real vacancies or hiring recommendations.
- Use fictional data for demos. Do not collect sensitive personal information.
- Do not deploy publicly with the development settings or secret key unchanged.

## Windows setup (PowerShell terminal in VS Code)

```powershell
py --version
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py makemigrations talent
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

If PowerShell blocks virtual-environment activation, use Command Prompt in VS Code and run:
```bat
.venv\Scripts\activate.bat
```

## First demo
1. Enter a fictional candidate name.
2. Enter skills such as `HTML, CSS, Python, Git, communication`.
3. Describe a project or self-learning experience.
4. For the practical challenge, mention relevant ideas such as labels/accessibility, input validation, security, and testing.
5. View the passport, sample job matches, rubric indicators, and next-step checklist.

## GitHub
Create an empty repository named `skillproof` on GitHub (do not add README, license, or .gitignore online). Then run:
```powershell
git init
git add .
git commit -m "Build SkillProof MVP foundation"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/skillproof.git
git push -u origin main
```
Replace `YOUR-USERNAME` with your GitHub username.

## Next build steps
- Add user accounts and consent before storing real candidate data.
- Add a proper rubric and human-review workflow.
- Add real vacancy data only through an authorized source.
- If using an AI API later, keep keys in environment variables and label AI-generated feedback clearly.
