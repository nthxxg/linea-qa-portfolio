-- LQ-70 · Test data for Playwright in CI (runs AFTER the app's own seed).
-- Copies the shape of the local test data the e2e suite uses (e2e/utils/test-data.ts):
--   * customer qa_pw (verified, active)      -> auth.setup.ts, flows 1-5
--   * product "Lắc tay Bạc đính đá 060275"   -> one variant VTB-001-36-SILV, Bạc / size 36, 800,000
-- The admin account comes from the app seed (admin / admin123).
-- Fixed ids (ci_*) so a rerun fails loudly instead of creating duplicates.
-- :pw_hash = bcrypt hash of PW_PASSWORD, made by the workflow (never a real password).

BEGIN;

INSERT INTO users (id, email, username, "passwordHash", "firstName", "lastName", role, "isActive", "emailVerifiedAt", "updatedAt")
VALUES ('ci_user_qa_pw', 'qa_pw@ci.example.com', 'qa_pw', :'pw_hash', 'qa_pw', 'CI', 'CUSTOMER', true, now(), now());

INSERT INTO products (id, name, slug, "shortDescription", "categoryId", price, "costPrice", sku, "stockQuantity", status, "hasVariants", "updatedAt")
SELECT 'ci_prod_vtb', 'Lắc tay Bạc đính đá 060275', 'lac-tay-bac-dinh-da-060275', 'CI test product',
       c.id, 800000, 320000, 'VTB-001', 100, 'ACTIVE', true, now()
FROM categories c WHERE c.slug = 'vong-tay';

INSERT INTO materials (id, "productId", value, label, "colorHex", "displayOrder", "updatedAt")
VALUES ('ci_mat_silver', 'ci_prod_vtb', 'Silver', 'Bạc', '#C0C0C0', 1, now());

INSERT INTO sizes (id, "productId", value, unit, "displayOrder", "updatedAt")
VALUES ('ci_size_36', 'ci_prod_vtb', '36', 'mm', 1, now());

INSERT INTO product_variants (id, "productId", sku, price, "costPrice", "stockQuantity", "isActive", "updatedAt")
VALUES ('ci_var_vtb_36_silv', 'ci_prod_vtb', 'VTB-001-36-SILV', 800000, 320000, 100, true, now());

INSERT INTO product_variant_attributes (id, "variantId", name, value) VALUES
  ('ci_attr_mat',  'ci_var_vtb_36_silv', 'Material', 'Silver'),
  ('ci_attr_size', 'ci_var_vtb_36_silv', 'Size',     '36');

INSERT INTO product_images (id, "productId", url, "altText", "isPrimary", "displayOrder")
VALUES ('ci_img_vtb', 'ci_prod_vtb', '/images/eclipse.jpg', 'Lắc tay Bạc đính đá 060275', true, 0);

COMMIT;

-- Readiness check (rule 12): the run stops here if the data is not what the tests need.
DO $$
DECLARE n int;
BEGIN
  SELECT count(*) INTO n FROM users WHERE username IN ('qa_pw','admin') AND "isActive" AND "emailVerifiedAt" IS NOT NULL;
  IF n <> 2 THEN RAISE EXCEPTION 'CI data: expected qa_pw + admin verified/active, got %', n; END IF;
  SELECT count(*) INTO n FROM product_variants WHERE sku = 'VTB-001-36-SILV' AND "stockQuantity" >= 7 AND "isActive";
  IF n <> 1 THEN RAISE EXCEPTION 'CI data: VTB-001-36-SILV missing or stock < 7'; END IF;
END $$;
