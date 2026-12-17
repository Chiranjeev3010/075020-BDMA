Retail MongoDB assignment
Install MongoDB Community Server, MongoDB Database Tools and mongosh.
Run these commands in a terminal from the extracted folder (fresh database):
mongoimport --db retail_analytics --collection customers --file customers.json --jsonArray
mongoimport --db retail_analytics --collection products --file products.json --jsonArray
mongoimport --db retail_analytics --collection orders --file orders.json --jsonArray
mongosh --file retail_queries.js
Optional: import orders_raw.json into a separate orders_raw collection for inspection.
To regenerate data: python generate_retail.py
