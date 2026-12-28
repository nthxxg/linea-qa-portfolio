-- Run #9 data check (LQ-87). READ ONLY: these queries change nothing. Run on linea_test.

-- Query 1: delivered orders of qa_a that never had a return request and are still inside the 7 days.
SELECT o."orderCode", o."deliveredAt", o.subtotal, o."discountAmount" AS discount,
       o."shippingFee" AS ship, o."totalAmount" AS total, vo.type AS voucher_type,
       string_agg(v.sku || ' x' || i.quantity, ', ') AS items
FROM orders o
JOIN users u ON u.id = o."userId"
JOIN order_items i ON i."orderId" = o.id
LEFT JOIN product_variants v ON v.id = i."variantId"
LEFT JOIN vouchers vo ON vo.id = o."voucherId"
WHERE u.username = 'qa_a' AND o.status = 'DELIVERED'
  AND o."deliveredAt" > now() - interval '7 days'
  AND NOT EXISTS (SELECT 1 FROM return_requests r WHERE r."orderId" = o.id)
GROUP BY o.id, vo.type
ORDER BY o."deliveredAt" DESC;

-- Query 2: vouchers that work today, and the stock of the test product.
SELECT 'voucher' AS kind, vo.code AS name, vo.type::text AS type, vo."minOrderValue" AS min_order,
       vo."usedCount" || '/' || COALESCE(vo."usageLimit"::text, 'no limit') AS used,
       vo."usageLimitPerUser" AS per_user, NULL::int AS stock
FROM vouchers vo
WHERE vo."isActive" AND now() BETWEEN vo."validFrom" AND vo."validTo"
UNION ALL
SELECT 'product', v.sku, NULL, NULL, NULL, NULL, v."stockQuantity"
FROM product_variants v WHERE v.sku = 'VTB-001-36-SILV'
ORDER BY 1, 2;
