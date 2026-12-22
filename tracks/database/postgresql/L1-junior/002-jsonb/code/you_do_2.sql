SELECT jsonb_array_elements_text(attrs -> 'tags') AS tag FROM products WHERE id = 2;
