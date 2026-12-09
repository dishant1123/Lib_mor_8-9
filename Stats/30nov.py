"""
1.
<p>Build a DataFrame named 'variable_types' with one row per column of 'fest_registrations.csv' and the columns column, data_type (Numerical-Discrete, Numerical-Continuous, Categorical-Nominal or Categorical-Ordinal) and three example values. Define the data_type values yourself in a dictionary. Constraint: Use `select_dtypes` to check that every column you marked numerical really is numeric.</p>
2.
<p>Build a business summary table named 'event_summary' using `groupby('event_type')`, with the number of registrations, total revenue in rupees, average tickets bought and average feedback_score for each event, sorted by revenue. Save it as 'event_summary.csv' and add a column promote_first that is True only for the event with the highest total revenue.</p>
3.
<p>Create a machine-learning-ready feature matrix `X` of shape (400, 5) as a float NumPy array, using year, tickets_bought, amount_paid_inr, ticket_type coded as Free = 0, Standard = 1, VIP = 2, and branch coded as numbers. Create a target vector `y` that is 1 when feedback_score is 4 or more, else 0. Save both with `np.savez` as 'fest_ml_ready.npz'. Constraint: Do not use scikit-learn.</p>
4.
<p>Generate 400 registrations for a fictional college fest in a notebook named 'fest_stats_intro.ipynb', with student_id, branch (5 branches), year (1 to 4), event_type (Dance, Coding, Quiz, Music or Robotics), ticket_type (Free, Standard or VIP), tickets_bought (1 to 6), amount_paid_inr (Free = 0, Standard = 200, VIP = 500 per ticket) and feedback_score (1 to 5). Use `np.random.seed(42)` and save the data as 'fest_registrations.csv'.</p>
"""

