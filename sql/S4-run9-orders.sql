-- Run #9 orders (LQ-87). READ ONLY: this query changes nothing. Run on linea_test.
-- The orders qa_a placed today that are still waiting, oldest first, with the stock of the test product.
SELECT o."orderCode", o.status, vo.code AS voucher, o.subtotal, o."discountAmount" AS discount,
       o."shippingFee" AS ship, o."totalAmount" AS total, p.method, p.status AS pay,
       v.sku, i.quantity, v."stockQuantity" AS stock_now
FROM orders o
JOIN users u ON u.id = o."userId"
JOIN payments p ON p."orderId" = o.id
JOIN order_items i ON i."orderId" = o.id
JOIN product_variants v ON v.id = i."variantId"
LEFT JOIN vouchers vo ON vo.id = o."voucherId"
WHERE u.username = 'qa_a' AND o.status = 'PENDING'
  AND o."createdAt" > now() - interval '12 hours'
ORDER BY o."createdAt";
