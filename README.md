# Bridge AI – A Helpful Guide for International Students

**CSC 425 – Artificial Intelligence**

**Developed by:** Yunish Bogati and Abhishek Siwakoti  
**Northern Kentucky University**

## About the Project

Bridge AI is a web application designed to help international students adjust to college life in the United States. As international students, we understand how confusing it can be to figure out the American education system, prepare for internships, manage finances, and keep track of important deadlines.

We wanted to build something that brings these everyday student needs together in one place.

Our goal is to make Bridge AI a simple and useful companion that helps students understand what they need to do next, especially when preparing for their careers.

## What Can Bridge AI Do?

### 1. Career Match
Students can choose a career role or paste a job description and select the technical skills they already know.

Bridge AI compares their skills with the job requirements and shows:

- Skills they already have
- Skills they are missing
- A skill-matching percentage
- Suggested skills to learn next

### 2. AI Learning Roadmap
Instead of just telling students which skills are missing, Bridge AI also suggests what they should learn first.

We use the A* search algorithm to find a learning path based on skill prerequisites and estimated study time.

For example, if a student wants to learn Docker, the system may suggest learning Linux first.

### 3. Job Application Tracker
Students can save job applications, track their current status, and organize follow-up dates.

### 4. Deadline Tracker
Students can add assignments, exams, and other important deadlines to help stay organized.

### 5. Budget Planner
Students can enter their monthly income and expenses to understand how much money they have remaining.

### 6. Student Assistant
Bridge AI includes a question-answering feature for common student topics, such as credit hours, internships, credit cards, and F-1 student basics.

It searches a small collection of prepared information and provides answers with useful reference links.

## How Does the AI Work?

Our project currently uses three main AI techniques:

**Skill Matching:** We use text processing and keyword recognition to identify technical skills from job descriptions. The system also recognizes alternative names for certain skills.

**A* Search Algorithm:** We use A* search to recommend learning paths while considering prerequisite skills and estimated learning hours.

**TF-IDF:** We use text similarity to find relevant answers to student questions from our prepared knowledge base.

These methods help us build a working AI system without requiring users to pay for an AI subscription or connect an external API.

## Technologies Used

- HTML – Website structure
- CSS – Website design and layout
- JavaScript – Website functionality and AI algorithms
- Python – Separate experiments and evaluation for our CSC 425 project
- GitHub – Version control and collaboration
- Browser Local Storage – Saving student information locally

## How to Run the Project

1. Download or clone this repository.
2. Open the project folder.
3. Double-click `index.html` to open the website in your browser.
4. Alternatively, open `OPEN_BRIDGE_AI.html`, which includes the website in a single file.
5. Start exploring the different features.

No account, API key, or additional installation is required to use the website.

To run the JavaScript tests, install Node.js and use:

`npm test`

## Project Structure

- `index.html` – Main website
- `style.css` – Website colors, layout, and design
- `app.js` – Website interactions and functionality
- `engine.js` – AI matching, A* search, and question retrieval
- `data.js` – Sample skills, career roles, and student information
- `OPEN_BRIDGE_AI.html` – Standalone version of the website
- `tests/` – Automated tests for the AI algorithms

## Project Progress

**Milestone 1:** We identified the problems international students face and planned our project.

**Milestone 2:** We developed our first working prototype, including the career skill matcher and basic website features.

**Milestone 3:** We improved the AI implementation, tested skill recognition and learning recommendations, and compared our approach with simpler baseline methods.

Our evaluation experiments are documented separately from the student-facing website.

## Current Limitations

Bridge AI is still a student project and has some limitations.

- The skill matcher recognizes a predefined list of skills.
- The job roles are examples, not live job openings.
- Learning-hour estimates are illustrative.
- The Student Assistant uses prepared information rather than generating new answers like ChatGPT.
- Saved information stays in the user's browser.
- The application does not send automatic notifications.

Information related to immigration, finances, and academic requirements should always be confirmed with official university or government sources.

## Future Improvements

As we continue developing Bridge AI, we hope to add more career skills, improve how student questions are understood, expand the available resources, and make the application more useful for students from different universities.

We also want to collect feedback from students to understand which features help them the most.

## Team Contributions

**Yunish Bogati:** AI skill-matching logic, recommendation algorithms, sample data, testing, and evaluation.

**Abhishek Siwakoti:** Website design, frontend development, application tracker, and interface integration.

**Both team members:** Project planning, testing, documentation, and presentation preparation.

## Useful Resources

- [O*NET Online](https://www.onetonline.org/)
- [Northern Kentucky University](https://www.nku.edu/)
- [Consumer Financial Protection Bureau](https://www.consumerfinance.gov/)
- [Study in the States](https://studyinthestates.dhs.gov/)

---

**Bridge AI | CSC 425 – Artificial Intelligence**

*Built to make college life a little easier for international students.*
