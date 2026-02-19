📊 Bincom Election Result Aggregation System
📌 Overview

This project was developed as part of the Bincom Python Developer Internship assessment.

The system aggregates polling unit election results to estimate Local Government Area (LGA) totals and allows entry of new polling unit results.

The database used is bincom_test.sql, containing dummy 2011 election data for Delta State (State ID: 25).

🏗 Project Features
✅ Question 1

Displays results for an individual polling unit.

Route: /polling-unit/<polling_unit_id>

Fetches party scores from announced_pu_results

✅ Question 2

Displays summed total results of all polling units under a selected LGA.

Route: /lga

Uses SQL SUM() aggregation

Does NOT use announced_lga_results (as instructed)

✅ Question 3

Stores results for all parties for a new polling unit.

Route: /add-result

Inserts party results into announced_pu_results

🛠 Technologies Used

Python 3

Flask

MySQL

SQL Aggregation Functions

🚀 How to Run

Import bincom_test.sql into MySQL

Install dependencies:

pip install -r requirements.txt


Run:

python run.py


Visit:

http://127.0.0.1:5000/lga