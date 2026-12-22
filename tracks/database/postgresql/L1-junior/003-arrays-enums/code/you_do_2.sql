SELECT grp, array_agg(letter ORDER BY letter) AS letters
FROM (VALUES (1, 'b'), (1, 'a'), (2, 'c')) AS v (grp, letter)
GROUP BY grp
ORDER BY grp;
