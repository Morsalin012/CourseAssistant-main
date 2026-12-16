<h1 align="center">Course Assistant</h1>
<div align="center">
  <strong>Course Manager and Tracker</strong>
</div>
<br>
<div align="center">
  <!-- Release Version -->
    <img src="https://img.shields.io/github/tag/ehsan18t/CourseAssistant?color=blue&label=Release&style=for-the-badge" alt="Release Version" />
  <!-- Last Updated (Does not show Date, Only month and year)-->
    <!-- <img src="https://img.shields.io/github/release-date/ehsan18t/CourseAssistant?color=green&label=Updated&style=for-the-badge" alt="Release Date" /> -->
  <!-- Downloads Size -->
    <img src="https://img.shields.io/github/repo-size/ehsan18t/CourseAssistant?color=orange&label=Size&style=for-the-badge" alt="Downloads Size" />
  <!-- Download counts -->
    <img src="https://img.shields.io/github/downloads/ehsan18t/CourseAssistant/total?color=green&style=for-the-badge" alt="Download Count" />
</div>


&nbsp;
&nbsp;
## 💠 **Introductions**
  An allrounder helper for undergraduate student. <sub>(check screenshots)</sub>
    <br>
    <br>

&nbsp;
&nbsp;
## 📜 **Features**
<details>
  <summary> Share Contents</summary>

    * Upload course materials with a title, course code, description, and file.
    * Browse and search approved materials, and leave comments or reactions.
</details>


<details>
  <summary> Request Contents</summary>

    * Details of the content-request workflow will be added later.
</details>

<details>
  <summary> Track Results</summary>

    * Organize semesters, courses, and assessments, and record expected and obtained marks.
</details>

<details>
  <summary> Content Suggestion</summary>

    * Submitted course materials can be reviewed before being shared with other students.
</details>

<details>
  <summary> Visualize Progression</summary>

    * View expected and obtained GPA and CGPA, and explore hypothetical results.
</details>

<details>
  <summary> Study Group</summary>

    * Create or join course study groups and chat with group members or classmates.
</details>

&nbsp;
&nbsp;
## 🚀 **Run Locally**

You will need Python, Node.js, and npm installed.

1. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   On Windows, activate it with:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

2. Install dependencies, build the CSS, and prepare the database:

   ```bash
   pip install -r requirements.txt
   npm install
   python build.py
   python manage.py migrate
   ```

3. Start the development server:

   ```bash
   python manage.py runserver
   ```

4. Visit `http://127.0.0.1:8000/install/` to configure the university and create the initial administrator account.

<!-- 
## ⬇ **Downloads**
</strong>Will be added later</strong>
<br>
<br> -->
<!-- <a href="https://github.com/ehsan18t/CourseAssistant/releases"><img alt="GitHub release (latest by date including pre-releases)" src="https://img.shields.io/github/downloads-pre/ehsan18t/CourseAssistant/latest/total?color=red&label=Download%20latest&style=for-the-badge"></a> -->

&nbsp;
## 🖼️ **Screenshots**
<details id="screenshots-gallery">
  <summary><strong>Click here to view my screenshots</strong></summary>

  ### Sign in
  [![Sign-in page](screenshots/sign-in.png)](screenshots/sign-in.png)

  ### Home
  [![Home page without content](screenshots/home-empty.png)](screenshots/home-empty.png)

  ### Profile
  [![Profile page](screenshots/profile.png)](screenshots/profile.png)

  ### Assessment
  [![Assessment page](screenshots/assessment.png)](screenshots/assessment.png)

  ### Assessment types
  [![Assessment types](screenshots/assessment-types.png)](screenshots/assessment-types.png)

  ### Assessment mark distribution
  [![Assessment mark distribution](screenshots/assessment-distribution.png)](screenshots/assessment-distribution.png)

  ### Semester
  [![Semester page](screenshots/semester.png)](screenshots/semester.png)

  ### Semester GPA chart
  [![Semester GPA chart](screenshots/semester-gpa.png)](screenshots/semester-gpa.png)

  ### Course GPA
  [![Course GPA](screenshots/course-gpa.png)](screenshots/course-gpa.png)

  ### Home with shared content
  [![Home page with shared content](screenshots/home-content.png)](screenshots/home-content.png)
</details>

&nbsp;
## ⁉️ **FAQ**
<details>
  <summary> ✔️ Will be added later.</summary>
<br>
  &nbsp; &nbsp; &nbsp;🅰️ Will be added later.

</details>

&nbsp;
## 🔆 **Need Help?**
**Maintainer:** [Morsalin012](https://github.com/Morsalin012)\
**GitHub Repository:** [CourseAssistant-main](https://github.com/Morsalin012/CourseAssistant-main)
