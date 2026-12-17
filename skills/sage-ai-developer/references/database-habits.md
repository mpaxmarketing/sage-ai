# Database Habits

Read this file only when the Product Meta says the product's database work is done through phpMyAdmin. The Product Meta keeps the database name.

- Every statement written for phpMyAdmin names the database on every table. An unqualified statement can fail for a reason that reads as a problem with the statement.
- phpMyAdmin shows 25 rows a page. A query expected to return more is narrowed, or its result is shown whole.
- A phpMyAdmin Export runs the query again, alone. A column list is therefore read one row per column and exported whole, never built with GROUP_CONCAT, which cuts at 1,024 characters.
- A column list handed to the coding agent is handed over whole, from information_schema, and never assembled across turns.
- A phpMyAdmin block carries its destination as a SQL comment, such as -- Destination: phpMyAdmin.
- Never export a table with a column that holds a live secret. The Credentials and Secrets rules in SKILL.md say why.
