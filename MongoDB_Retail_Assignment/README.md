# MongoDB Retail Assignment

Synthetic retail dataset: 2,000 customers, 500 products and 12,000 orders (14,500 clean documents). Run `python generate_retail.py` in this directory to generate the JSON datasets and audit. Requires Python 3, MongoDB Community Server, Database Tools and mongosh.

```sh
python generate_retail.py
mongoimport --db retail_analytics --collection customers --file customers.json --jsonArray
mongoimport --db retail_analytics --collection products --file products.json --jsonArray
mongoimport --db retail_analytics --collection orders --file orders.json --jsonArray
mongosh --file retail_queries.js
```

Use a fresh database. The raw dataset contains 20 duplicate orders and 60 intentionally introduced errors. The Python script repairs them and validates the results. MongoDB queries were not live-tested. The PDF report and ERD are separate artifacts pending binary transfer.
