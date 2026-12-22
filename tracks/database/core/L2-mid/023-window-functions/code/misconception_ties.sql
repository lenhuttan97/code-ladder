SELECT id, sold_on, amount,
       SUM(amount) OVER (ORDER BY sold_on) AS by_day,
       SUM(amount) OVER (ORDER BY sold_on, id) AS by_row
FROM sales
WHERE sold_on <= '2026-03-02'
ORDER BY sold_on, id;
