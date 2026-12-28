-- M10 Returns (LQ-82) test data readiness, 22/12/2026. READ ONLY: this query changes nothing.
-- DBeaver: connection linea_test, paste, Ctrl+Enter. One row per data item. Times are Vietnam time.
SELECT '1 order' AS item, o."orderCode" AS name,
       o.status::text
       || ' | ' || COALESCE((SELECT string_agg(COALESCE(v.sku, i."productName") || ' x' || i.quantity, ', ')
                             FROM order_items i LEFT JOIN product_variants v ON v.id = i."variantId"
                             WHERE i."orderId" = o.id), 'no items')
       || ' | goods ' || o.subtotal || ', discount ' || o."discountAmount"
       || ', ship ' || o."shippingFee" || ', total ' || o."totalAmount"
       || ' | pay ' || COALESCE(p.method::text || ' ' || p.status::text, '-')
       || ' | delivered ' || COALESCE(to_char(o."deliveredAt" + interval '7 hours', 'DD/MM HH24:MI'), '-') AS value
FROM orders o
JOIN users u ON u.id = o."userId"
LEFT JOIN payments p ON p."orderId" = o.id
WHERE u.username = 'qa_a' AND o.status::text IN ('DELIVERED', 'RETURN_REQUESTED', 'RETURNED')
UNION ALL
SELECT '2 return request', o."orderCode",
       r.status::text || ' | reason: ' || left(r.reason, 60)
       || ' | refund ' || COALESCE(r."refundAmount"::text, '-')
       || ' | sent ' || to_char(r."createdAt" + interval '7 hours', 'DD/MM HH24:MI')
FROM return_requests r JOIN orders o ON o.id = r."orderId"
UNION ALL
SELECT '3 spare PENDING orders', 'qa_a',
       COUNT(*) || ' orders, ' || COUNT(*) FILTER (WHERE o."voucherId" IS NOT NULL) || ' with voucher'
FROM orders o JOIN users u ON u.id = o."userId"
WHERE u.username = 'qa_a' AND o.status::text = 'PENDING'
UNION ALL
SELECT '4 stock', v.sku, v."stockQuantity"::text
FROM product_variants v WHERE v.sku = 'VTB-001-36-SILV'
UNION ALL
SELECT '5 account', username, role::text || ', active=' || "isActive"
FROM users WHERE username IN ('qa_a', 'admin', 'staff')
ORDER BY 1, 2;
