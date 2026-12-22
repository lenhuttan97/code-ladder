UPDATE products SET attrs = (attrs || '{"color": "xanh"}') - 'size' WHERE id = 1;
UPDATE products SET attrs = jsonb_set(attrs, '{dim,width}', '90') WHERE id = 3;
SELECT id, attrs FROM products WHERE id IN (1, 3) ORDER BY id;
