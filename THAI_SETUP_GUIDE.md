# Odoo 18 Thai Accounting Setup Guide

## Initial Setup Steps

### 1. First Time Database Creation

When you first access Odoo at `http://localhost:8069`:

1. **Create Database**:
   - Database Name: `thai_accounting_demo`
   - Email: `admin@example.com`
   - Password: `admin`
   - Phone: `+66 2 123 4567`
   - Language: **Thai (ภาษาไทย)** or **English (US)**
   - Country: **Thailand**
   - Check "Load demonstration data" for training purposes

### 2. Install Thai Localization Modules

After database creation, install these modules:

#### Essential Thai Modules:
```
Apps → Search → Install:
✓ Thailand - Accounting (l10n_th)
✓ Thai Accounting Reports (l10n_th_reports)
✓ Account Accountancy (account_accountant)
✓ Invoicing (account)
✓ Thai Tax Report (l10n_th_tax_report)
✓ Thai Withholding Tax (l10n_th_withholding_tax)
```

### 3. Configure Thai Chart of Accounts

**Settings → Invoicing → Fiscal Localization:**
- Select: **Thailand - Chart of Accounts (Thai GAAP)**

**Chart of Accounts Structure (Thai GAAP):**

| Code Range | Category |
|------------|----------|
| 1xxxx | Assets (สินทรัพย์) |
| 2xxxx | Liabilities (หนี้สิน) |
| 3xxxx | Equity (ส่วนของผู้ถือหุ้น) |
| 4xxxx | Revenue (รายได้) |
| 5xxxx | Expenses (ค่าใช้จ่าย) |
| 6xxxx | Other Expenses |

### 4. Thai Tax Configuration

**Settings → Invoicing → Taxes:**

| Tax Name | Rate | Type | Thai Tax ID |
|----------|------|------|-------------|
| VAT 7% (Output) | 7% | Sales | 0105532012345 |
| VAT 7% (Input) | 7% | Purchase | 0105532012345 |
| Withholding Tax 3% | 3% | Purchase | - |
| Withholding Tax 5% | 5% | Purchase | - |
| Withholding Tax 10% | 10% | Purchase | - |

### 5. Company Information (Thai Context)

**Settings → General Settings → Companies:**

```
Company Name: บริษัท ตัวอย่าง จำกัด (Example Company Ltd.)
Address: 123 ถนนสุขุมวิท แขวงคลองเตย เขตคลองเตย กรุงเทพฯ 10110
Tax ID: 0105532012345 (เลขประจำตัวผู้เสียภาษี)
Branch: สำนักงานใหญ่ (Head Office)
Phone: +66 2 123 4567
Email: info@example.co.th
Website: www.example.co.th
Currency: THB (Thai Baht - บาท)
Fiscal Year: January 1 - December 31
```

### 6. Bank Accounts (Thai Banks)

**Invoicing → Configuration → Bank Accounts:**

```
Bank: ธนาคารไทยพาณิชย์ (SCB)
Account Number: 123-4-56789-0
Account Name: บริษัท ตัวอย่าง จำกัด
Currency: THB

Bank: ธนาคารกสิกรไทย (KBank)
Account Number: 098-7-65432-1
Account Name: บริษัท ตัวอย่าง จำกัด
Currency: THB
```

### 7. Fiscal Year & Tax Periods

**Invoicing → Accounting → Fiscal Years:**
```
Name: ปีงบประมาณ 2567 (Fiscal Year 2024)
Start Date: 2024-01-01
End Date: 2024-12-31
Status: Open
```

### 8. Withholding Tax Configuration

**For Thai WHT (หัก ณ ที่จ่าย):**

Common WHT Types:
- ค่าบริการ / Service fees: 3%
- ค่าเช่า / Rent: 5%
- ค่าโฆษณา / Advertising: 2%
- ดอกเบี้ย / Interest: 15%
- เงินปันผล / Dividend: 10%

### 9. Thai Accounting Reports Setup

**Reports available after l10n_th installation:**
- ภ.พ.30 (VAT Report)
- ภ.ง.ด.1 (Withholding Tax Certificate)
- ภ.ง.ด.3 (Withholding Tax - Individual)
- ภ.ง.ด.53 (Withholding Tax - Corporate)
- งบดุล (Balance Sheet)
- งบกำไรขาดทุน (Profit & Loss)
- รายงานภาษีซื้อ/ขาย (Purchase/Sales Tax Report)

### 10. Product Categories for Thai Business

**Inventory → Configuration → Product Categories:**
```
📦 สินค้าทั่วไป (General Products)
📦 วัตถุดิบ (Raw Materials)
📦 สินค้าพร้อมขาย (Finished Goods)
📦 บริการ (Services)
📦 สินทรัพย์ถาวร (Fixed Assets)
```

---

## Quick Start Commands

```bash
# Start Odoo
cd odoo18-setup && podman-compose up -d

# View logs
podman-compose logs -f odoo

# Stop Odoo
podman-compose down

# Backup database
podman exec -it odoo18-db pg_dump -U odoo thai_accounting_demo > backup.sql

# Restore database
podman exec -i odoo18-db psql -U odoo -d thai_accounting_demo < backup.sql
```

---

## Troubleshooting

**Issue: Database connection failed**
```bash
# Check if database is running
podman ps

# Restart database
podman-compose restart db
```

**Issue: Permission errors**
```bash
# Fix permissions on volumes
podman unshare chown -R 101:101 ./addons
podman unshare chown -R 101:101 ./config
```

**Issue: Port already in use**
```bash
# Change ports in podman-compose.yml
# 8069:8069 → 8070:8069
```
