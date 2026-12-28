-- Run #9 stock history (LQ-87). READ ONLY: this query changes nothing. Run on linea_test.
-- Every stock change of the bracelet (VTB-001-36-SILV) on 25/12, oldest first, in Vietnam time.
--   change      = pieces out (minus) or back in (plus)
--   stock_after = stock right after that change, counted back from the stock now
SELECT to_char(t."createdAt" + interval '7 hours', 'HH24:MI:SS') AS vn_time,
       t.reason, t.quantity AS change,
       v."stockQuantity" - COALESCE(SUM(t.quantity) OVER (ORDER BY t."createdAt" DESC, t.id DESC
           ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING), 0) AS stock_after,
       o.status AS order_now, p.status AS pay_now,
       (SELECT string_agg(r.status::text || ' ' || COALESCE(r."refundAmount"::text, '-'), ', ') FROM return_requests r WHERE r."orderId" = o.id) AS request_now
FROM inventory_transactions t
JOIN product_variants v ON v.id = t."variantId"
LEFT JOIN orders o ON o.id = t."orderId"
LEFT JOIN payments p ON p."orderId" = o.id
WHERE v.sku = 'VTB-001-36-SILV' AND t."createdAt" >= '2026-12-24 17:00'
ORDER BY t."createdAt", t.id;
