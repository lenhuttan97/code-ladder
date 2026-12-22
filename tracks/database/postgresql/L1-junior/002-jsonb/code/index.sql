INSERT INTO products
SELECT n, 'Hàng ' || n, 1000, jsonb_build_object('code', n) FROM generate_series(10, 20000) AS n;
CREATE INDEX products_attrs_idx ON products USING gin (attrs);
ANALYZE products;
EXPLAIN (COSTS off) SELECT * FROM products WHERE attrs @> '{"code": 500}';
EXPLAIN (COSTS off) SELECT * FROM products WHERE attrs ->> 'code' = '500';
