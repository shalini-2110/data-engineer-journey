# 10087. Find all posts which were reacted to with a heart

| Field | Value |
|---|---|
| Platform | StrataScratch |
| Difficulty | Unknown |
| Category | SQL |
| Link | [Find all posts which were reacted to with a heart](https://platform.stratascratch.com/coding/10087-find-all-posts-which-were-reacted-to-with-a-heart) |

## Problem Statement

### Find all posts which were reacted to with a heart

Last Updated: December 2026

 Easy

ID 10087

658

Find all posts which were reacted to with a heart. For such posts output all columns from facebook\_posts table.

##### Tables

facebook\_reactions

facebook\_posts

##### This question is part of an interview loop

See the full interview round by round, with questions for each stage.

[Meta · Data Engineer](https://platform.stratascratch.com/interview-loops/meta/data-engineer)[Meta · BI Analyst](https://platform.stratascratch.com/interview-loops/meta/bi-analyst)[Big Tech platforms · Analytics Engineer](https://platform.stratascratch.com/interview-loops/big-tech-platforms/analytics-engineer)

---

---

##### facebook\_reactions

poster:bigintfriend:bigintreaction:textdate\_day:bigintpost\_id:bigint

##### facebook\_posts

post\_id:bigintposter:bigintpost\_text:textpost\_keywords:textpost\_date:date

---

##### Recommended Easy Interview Questions

- ID 2002[Submission Types](https://platform.stratascratch.com/coding/2002-submission-types)
- ID 2004[Number of Comments Per User in 30 days before 2020-02-10](https://platform.stratascratch.com/coding/2004-number-of-comments-per-user-in-past-30-days)
- ID 2006[Users Activity Per Month Day](https://platform.stratascratch.com/coding/2006-users-activity-per-month-day)

##### Recommended Questions from the Same Companies

- ID 2168[Users Missing Phone Numbers](https://platform.stratascratch.com/coding/2168-users-missing-phone-numbers)
- ID 10569[VR App Sessions](https://platform.stratascratch.com/coding/10569-vr-app-sessions)
- ID 10568[Daily Revenue](https://platform.stratascratch.com/coding/10568-daily-revenue)

## Expected Output

| post_id | poster | post_text | post_keywords | post_date |
| --- | --- | --- | --- | --- |
| 1 | 1 | Lebron James is top class. | [basketball,lebron_james,nba] | 2019-01-02 |
