CREATE OR REPLACE TABLE regions AS
SELECT * FROM (VALUES
    ('North', 'Priya'), ('South', 'Arjun'),
    ('East',  'Neha'),  ('West',  'Vikram')
) AS t(region, manager);