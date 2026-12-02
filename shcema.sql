Make a new file called schema.sql in the project folder. One column for each field in the form, plus an ID
column.
DROP TABLE IF EXISTS items;
CREATE TABLE items (
item_id INTEGER PRIMARY KEY,
description TEXT,
location TEXT,
date_found TEXT
):