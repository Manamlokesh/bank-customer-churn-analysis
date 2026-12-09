# Bank Customer Churn and Retention

Practice project on **synthetic data**, built with AI assistance. No employer or customer data.

## Business question
Which customers are most likely to leave?

## Tools
Python, SQL (SQLite), pandas, Matplotlib

## Run
```bash
pip install -r requirements.txt
python analysis.py
```

## Results (20,000 synthetic customers)
- Churn is 26.5% after a complaint, 9.1% without one.
- Churn falls from 13.4% (1 product) to 5.8% (3 products).
- Inactive customers: 15.1%. Active: 7.9%.

## Daily workflow
1. Pick one question or improvement.
2. Write or change the code, with comments.
3. Run it and check the numbers.
4. Commit with a short, clear message.
5. Add a line to the development log.

## Development log
- 2026-12-08: First version: data generator, SQL segments, chart and documentation.

## Next steps
- Add cohort analysis.
- Build a Tableau dashboard.

## Limitations
The findings reflect assumptions in the data generator, not real customer behaviour.
