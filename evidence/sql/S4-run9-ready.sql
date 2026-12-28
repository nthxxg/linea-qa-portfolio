-- Run #9 readiness, one row per case (LQ-87). READ ONLY: this query changes nothing. Run on linea_test.
-- ready = YES: the data of this case is right and not used yet.
WITH od AS (
  SELECT right(o."orderCode", 3) AS n, o.id, o.status::text AS status, p.status::text AS pay, o.subtotal::int AS sub,
         o."shippingFee"::int AS ship, o."discountAmount"::int AS disc, o."totalAmount"::int AS total, vo.code AS voucher,
         (SELECT COUNT(1) FROM voucher_usages x WHERE x."orderId" = o.id) AS uses,
         (SELECT COUNT(1) FROM return_requests r WHERE r."orderId" = o.id) AS requests
  FROM orders o JOIN users u ON u.id = o."userId" JOIN payments p ON p."orderId" = o.id
  LEFT JOIN vouchers vo ON vo.id = o."voucherId"
  WHERE u.username = 'qa_a' AND o."orderCode" LIKE 'ORD-20261225-%'
), c(case_id, n, need) AS (VALUES
  ('154', '002', 'amounts 1600000 + 30000 - 0 = 1630000'),
  ('186', '004', 'amounts 800000 + 30000 - 30000 = 800000, voucher QA_SHIP'),
  ('222', '005', 'PENDING, voucher used 1 time'),
  ('215', '002', 'PENDING'),
  ('220', '003', 'PENDING, payment PENDING'),
  ('234 + 235', '002', 'no return request, total 1630000'),
  ('236', '003', 'no return request, total 780000, QA_PCT50'),
  ('248', '004', 'no return request, total 800000, QA_SHIP'),
  ('239', '006', 'no return request, total 1630000')
)
SELECT c.case_id, 'ORD-20261225-' || c.n AS data, c.need,
       concat_ws(' · ', od.status, 'pay ' || od.pay, od.sub || ' + ' || od.ship || ' - ' || od.disc || ' = ' || od.total,
                 od.voucher, 'voucher uses ' || od.uses, 'requests ' || od.requests) AS now,
       CASE WHEN CASE c.case_id
         WHEN '154' THEN od.sub = 1600000 AND od.ship = 30000 AND od.disc = 0 AND od.total = 1630000
         WHEN '186' THEN od.sub = 800000 AND od.total = 800000 AND od.voucher = 'QA_SHIP'
         WHEN '222' THEN od.status = 'PENDING' AND od.voucher = 'QA_PCT50' AND od.uses = 1
         WHEN '215' THEN od.status = 'PENDING'
         WHEN '220' THEN od.status = 'PENDING' AND od.pay = 'PENDING'
         WHEN '234 + 235' THEN od.status IN ('PENDING', 'DELIVERED') AND od.requests = 0 AND od.total = 1630000
         WHEN '236' THEN od.status IN ('PENDING', 'DELIVERED') AND od.requests = 0 AND od.total = 780000
         WHEN '248' THEN od.status IN ('PENDING', 'DELIVERED') AND od.requests = 0 AND od.total = 800000
         WHEN '239' THEN od.status IN ('PENDING', 'DELIVERED') AND od.requests = 0 AND od.total = 1630000
       END THEN 'YES' ELSE 'NO' END AS ready
FROM c LEFT JOIN od ON od.n = c.n
UNION ALL
SELECT '154 + 186', 'bracelet stock', 'at least 3 pieces', v."stockQuantity" || ' pieces',
       CASE WHEN v."stockQuantity" >= 3 THEN 'YES' ELSE 'NO' END
FROM product_variants v WHERE v.sku = 'VTB-001-36-SILV'
UNION ALL
SELECT '186', 'voucher QA_SHIP', 'active, not expired, uses left', vo."usedCount" || ' of ' || COALESCE(vo."usageLimit"::text, 'no limit') || ' used',
       CASE WHEN vo."isActive" AND now() < vo."validTo" AND (COALESCE(vo."usageLimit", 0) = 0 OR vo."usedCount" < vo."usageLimit") THEN 'YES' ELSE 'NO' END
FROM vouchers vo WHERE vo.code = 'QA_SHIP'
UNION ALL
SELECT '249', 'bracelet cost price', '400000, product on sale', p."costPrice"::int || ', ' || p.status::text,
       CASE WHEN p."costPrice" = 400000 AND p.status::text = 'ACTIVE' THEN 'YES' ELSE 'NO' END
FROM products p WHERE p.slug = 'lac-tay-bac-dinh-da-060275'
UNION ALL
SELECT '249', 'user staff', 'role STAFF, not locked', COALESCE(string_agg(u.role::text || CASE WHEN u."isActive" THEN ', active' ELSE ', LOCKED' END, ' / '), 'not found'),
       CASE WHEN bool_or(u.role::text = 'STAFF' AND u."isActive") THEN 'YES' ELSE 'NO' END
FROM users u WHERE u.username = 'staff'
UNION ALL
SELECT '250', 'products on sale / Shadowline', '8 on sale, Shadowline INACTIVE',
       COUNT(1) FILTER (WHERE p.status::text = 'ACTIVE' AND k."isActive") || ' on sale, Shadowline ' || COALESCE(MAX(p.status::text) FILTER (WHERE p.slug = 'shadowline'), 'not found'),
       CASE WHEN COUNT(1) FILTER (WHERE p.status::text = 'ACTIVE' AND k."isActive") = 8 AND COUNT(1) FILTER (WHERE p.slug = 'shadowline' AND p.status::text = 'INACTIVE') = 1 THEN 'YES' ELSE 'NO' END
FROM products p JOIN categories k ON k.id = p."categoryId"
UNION ALL
SELECT '251', 'code QA_NOLIMIT', 'must not exist yet', COUNT(1) || ' found', CASE WHEN COUNT(1) = 0 THEN 'YES' ELSE 'NO' END
FROM vouchers WHERE code = 'QA_NOLIMIT'
UNION ALL
SELECT '252', 'voucher list', 'more than 10 vouchers (2 pages)', COUNT(1) || ' vouchers', CASE WHEN COUNT(1) > 10 THEN 'YES' ELSE 'NO' END
FROM vouchers
UNION ALL
SELECT 'info', 'other orders today', 'none expected', COALESCE(string_agg(o."orderCode" || ' ' || o.status::text || ' ' || o."totalAmount"::int, ', ' ORDER BY o."orderCode"), 'none'), '-'
FROM orders o WHERE o."orderCode" LIKE 'ORD-20261225-%' AND right(o."orderCode", 3) NOT IN ('002', '003', '004', '005', '006', '007')
ORDER BY 1, 2;
