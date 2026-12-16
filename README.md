# Zomato orders: checking a public analysis

I studied a public SQL project on 150,281 food orders, then re-tested its usual conclusions on the raw data. Some did not hold up.

> **Credit:** the SQL, notebook, charts and solutions in this repo are the work of [Shaikh Borhan Uddin](https://github.com/ShaikhBorhanUddin/Zomato-Data-Analysis). What is added here is the re-check in [`check_findings.py`](check_findings.py) and this README. The data is the [Zomato Database on Kaggle](https://www.kaggle.com/datasets/anas123siddiqui/zomato-database).

## What the re-check found

| Common claim | What the data shows |
|---|---|
| Orders peak at weekends | **Only 0.36% of orders** fall on a Saturday or Sunday. That is far too few for food delivery, so the dates need questioning before any staffing decision. |
| Orders peak in the evening | **Can't be known.** The file has dates but no times. |
| Higher income means bigger orders | **No clear link.** The median order is between 500 and 514 in every income group. |
| A few customers drive sales | **True.** The top 1% of ordering customers bring in 25% of sales. |
| North Indian and Chinese food lead | **True.** They are tagged on 22% and 25% of matched orders. |

**The lesson:** look at how the data was recorded before explaining what it means. A chart of "peak days" looks fine until you notice there are almost no weekends.

```bash
pip install pandas
python check_findings.py
```

## The data

Five tables covering Oct 2017 to Jun 2020: 150,281 orders, 148,541 restaurants, 100,000 users, plus menus and food items.

![Entity diagram of the five tables](Images/zomato_erd.png)

## Files

| Folder | What it is | By |
|---|---|---|
| `check_findings.py` | the re-check | this repo |
| `SQL/` | tables, cleaning, keys and 14 analysis queries | Shaikh Borhan Uddin |
| `Solutions/` | query results and Tableau charts | Shaikh Borhan Uddin |
| `Dataset/` | data files and exploration notebook | Kaggle, Shaikh Borhan Uddin |
