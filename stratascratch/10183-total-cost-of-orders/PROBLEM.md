# 10183. Total Cost Of Orders

| Field | Value |
|---|---|
| Platform | StrataScratch |
| Difficulty | Unknown |
| Category | SQL |
| Link | [Total Cost Of Orders](https://platform.stratascratch.com/coding/10183-total-cost-of-orders) |

## Problem Statement

### Total Cost Of Orders

Last Updated: November 2026

 Easy

ID 10183

226

An e-commerce team wants to see how much each active customer has spent in total, to support customer value analysis. Calculate the total cost of all orders placed by each customer. Only include customers who have placed at least one order.

Output the customer ID, first name, and total order cost, sorted by first name in alphabetical order.

##### Tables

customers

orders

##### This question is part of an interview loop

See the full interview round by round, with questions for each stage.

[Amazon · Data Engineer](https://platform.stratascratch.com/interview-loops/amazon/data-engineer)[Big Tech platforms · Analytics Engineer](https://platform.stratascratch.com/interview-loops/big-tech-platforms/analytics-engineer)[E-commerce & retail · Analytics Engineer](https://platform.stratascratch.com/interview-loops/e-commerce-and-retail/analytics-engineer)[E-commerce & retail · Data Scientist](https://platform.stratascratch.com/interview-loops/e-commerce-and-retail/data-scientist)[E-commerce & retail · Data Engineer](https://platform.stratascratch.com/interview-loops/e-commerce-and-retail/data-engineer)[E-commerce & retail · Financial Analyst](https://platform.stratascratch.com/interview-loops/e-commerce-and-retail/financial-analyst)

---

All required columns and the first 5 rows of the solution are shown

| id | first\_name | sum |
| --- | --- | --- |
| 12 | Eva | 205 |
| 3 | Farida | 440 |
| 5 | Henry | 80 |
| 7 | Jill | 535 |
| 1 | Mark | 275 |

---

##### customers

id:bigintfirst\_name:textlast\_name:textcity:textaddress:textphone\_number:text

##### orders

id:bigintcust\_id:bigintorder\_date:dateorder\_details:texttotal\_order\_cost:bigint

---

##### Recommended Easy Interview Questions

- ID 2002[Submission Types](https://platform.stratascratch.com/coding/2002-submission-types)
- ID 2004[Number of Comments Per User in 30 days before 2020-02-10](https://platform.stratascratch.com/coding/2004-number-of-comments-per-user-in-past-30-days)
- ID 2006[Users Activity Per Month Day](https://platform.stratascratch.com/coding/2006-users-activity-per-month-day)

##### Recommended Questions from the Same Companies

- ID 2171[Customer Order Summary](https://platform.stratascratch.com/coding/2171-customer-order-summary)
- ID 2169[Contact Information Completeness](https://platform.stratascratch.com/coding/2169-contact-information-completeness)
- ID 2167[High Earners in Support Departments](https://platform.stratascratch.com/coding/2167-high-earners-in-support-departments)

## Expected Output

| id | first_name | sum |
| --- | --- | --- |
| 12 | Eva | 205 |
| 3 | Farida | 440 |
| 5 | Henry | 80 |
| 7 | Jill | 535 |
| 1 | Mark | 275 |
| 15 | Mia | 540 |
| 4 | William | 140 |
