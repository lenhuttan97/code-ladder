SELECT name, attrs ->> 'pages' AS pages FROM products WHERE attrs ->> 'pages' > '1000';
