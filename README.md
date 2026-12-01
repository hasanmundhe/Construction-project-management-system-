# Construction Project Planning, Material & Cost Management System

A beginner-friendly Civil Engineering project built with **Python, SQL and SQLite**.

## Project objective
To organize construction project information and demonstrate basic project planning, material tracking, cost monitoring and work-progress monitoring using a relational database.

## Features
- Store project name, location, budget, planned cost, actual cost and completion.
- View a project dashboard with cost difference and remaining budget.
- Maintain a material register with quantity, unit rate and calculated material cost.
- View activity-wise work progress.
- Add new material records.
- Store data in a local SQLite database file (`construction_project.db`).

## Technologies
- Python 3
- SQLite
- SQL (CREATE, INSERT, SELECT, JOIN)

## How to run
1. Install Python 3.
2. Download `main.py`.
3. Open a terminal in the project folder.
4. Run:

   ```bash
   python main.py
   ```

SQLite is included with Python, so no separate database installation is needed.

## Sample project data
The program creates a sample **G+1 Residential Building** project in Pune when run for the first time. The sample values are for demonstration and should not be represented as actual construction records.

## Database tables
- `projects` — project and cost details
- `materials` — material quantities and unit rates
- `progress_monitoring` — activity-wise completion

## Project URL
After uploading this folder to a public GitHub repository, paste that repository URL into your internship profile.

## Author
Alifa Hasan Mundhe
