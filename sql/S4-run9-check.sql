-- Run #9 check query (LQ-87). READ ONLY: this query changes nothing. Run on linea_test.
-- One row per Run #9 order. Run it before and after each case.
--   max_refund   = the most the shop may give back (free-shipping order: the full amount paid, D61)
--   voucher_uses = 1 while the order uses its voucher, 0 after a cancel
--   stock_now    = stock of the bracelet right now (same number on every row)
SELECT o."orderCode", o.status, p.status AS pay, o."deliveredAt", o."totalAmount" AS total,
       GREATEST(o."totalAmount" - CASE WHEN vo.type::text = 'FREE_SHIPPING' THEN 0 ELSE o."shippingFee" END, 0) AS max_refund,
       (SELECT string_agg(r.status::text, ', ' ORDER BY r."createdAt") FROM return_requests r WHERE r."orderId" = o.id) AS request,
       (SELECT string_agg(r."refundAmount"::text, ', ' ORDER BY r."createdAt") FROM return_requests r WHERE r."orderId" = o.id) AS refund,
       vo.code AS voucher,
       (SELECT COUNT(1) FROM voucher_usages vu WHERE vu."orderId" = o.id) AS voucher_uses,
       vo."usedCount" AS voucher_used_total,
       v."stockQuantity" AS stock_now,
       (SELECT string_agg(h."toStatus"::text, ' > ' ORDER BY h."createdAt") FROM order_status_history h WHERE h."orderId" = o.id) AS history
FROM orders o
JOIN payments p ON p."orderId" = o.id
JOIN order_items i ON i."orderId" = o.id
JOIN product_variants v ON v.id = i."variantId"
LEFT JOIN vouchers vo ON vo.id = o."voucherId"
WHERE o."orderCode" IN ('ORD-20261225-002', 'ORD-20261225-003', 'ORD-20261225-004',
                        'ORD-20261225-005', 'ORD-20261225-006', 'ORD-20261225-007')
ORDER BY o."orderCode";
