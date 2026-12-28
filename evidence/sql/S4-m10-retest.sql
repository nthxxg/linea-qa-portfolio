-- Retest of Run #8 (LINEA-235, 237, 238, 241, 245), 24/12/2026. READ ONLY: this query changes nothing.
-- Run it before the retest and again at every "SQL" step.
SELECT o."orderCode", o.status, p.status AS pay, r.status AS request,
       r."refundAmount" AS refund, o."totalAmount" - o."shippingFee" AS max_refund,
       v.sku, v."stockQuantity" AS stock,
       (SELECT COUNT(1) FROM inventory_transactions t
        WHERE t."orderId" = o.id AND t.type::text = 'RETURN_ADD') AS stock_in,
       (SELECT COUNT(1) FROM return_status_history h
        WHERE h."returnRequestId" = r.id AND h."toStatus"::text = 'COMPLETED') AS refund_times
FROM orders o
JOIN payments p ON p."orderId" = o.id
JOIN order_items i ON i."orderId" = o.id
JOIN product_variants v ON v.id = i."variantId"
LEFT JOIN return_requests r ON r."orderId" = o.id
WHERE o."orderCode" IN ('ORD-20261219-002', 'ORD-20261219-006', 'ORD-20261219-007', 'ORD-20261213-005')
ORDER BY o."orderCode";
