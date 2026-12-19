-- Run #6 (LQ-68) test data readiness, 19/12/2026. READ ONLY: this query changes nothing.
-- DBeaver: connection linea_test, paste, Ctrl+Enter. One row per data item.
SELECT 'account' AS item, username AS name,
       'active=' || "isActive" || ', verified=' || ("emailVerifiedAt" IS NOT NULL)
       || ', pwChanged=' || COALESCE(to_char("passwordChangedAt", 'DD/MM HH24:MI'), '-') AS value
FROM users WHERE username IN ('qa_a', 'qa_05', 'qa_b')
UNION ALL
SELECT 'cart', u.username, COALESCE(v.sku, p.name || ' (NO VARIANT)') || ' x' || ci.quantity
FROM cart_items ci
JOIN users u ON u.id = ci."userId"
JOIN products p ON p.id = ci."productId"
LEFT JOIN product_variants v ON v.id = ci."variantId"
WHERE u.username IN ('qa_a', 'qa_05')
UNION ALL
SELECT 'stock', v.sku, v."stockQuantity" || ' (variant active=' || v."isActive"
       || ', product ' || p.status || ', product stock ' || p."stockQuantity" || ')'
FROM product_variants v JOIN products p ON p.id = v."productId"
WHERE v.sku IN ('BT-Piper-Hoop-WHIT', 'VTB-001-36-SILV')
UNION ALL
SELECT 'voucher', code, 'active=' || "isActive" || ', used ' || "usedCount" || '/' || COALESCE("usageLimit"::text, 'no limit')
       || ', perUser ' || COALESCE("usageLimitPerUser"::text, '-') || ', until ' || to_char("validTo", 'DD/MM HH24:MI')
FROM vouchers WHERE code IN ('QA_PCT50', 'QA_FIX1M', 'QA_PCT10', 'QA_FIX100K', 'QA_SHIP')
UNION ALL
SELECT 'wishlist', u.username, p.name || ' (hasVariants=' || p."hasVariants" || ')'
FROM wishlist_items w JOIN users u ON u.id = w."userId" JOIN products p ON p.id = w."productId"
WHERE u.username IN ('qa_a', 'qa_05')
UNION ALL
SELECT 'order', "orderCode", 'subtotal ' || subtotal || ', ship ' || "shippingFee" || ', total ' || "totalAmount"
FROM orders WHERE "orderCode" = 'ORD-20261213-004'
ORDER BY 1, 2;
