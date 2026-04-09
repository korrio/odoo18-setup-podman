# 🇹🇭 Odoo 18 Thai Business Configuration Guide

## ✅ Automated Configuration Complete

The following have been configured:
- ✅ Company information (Thai business details)
- ✅ 4 Sample partners (customers & vendors with Thai Tax IDs)
- ✅ 3 POS configurations (Furniture, Clothing, Bakery in Thai)
- ✅ Sample products already loaded (83 products)

---

## 🔧 Manual Configuration Steps

### Step 1: Install Thailand Chart of Accounts

1. Go to **Settings** → **Invoicing** → **Fiscal Localization**
2. Click on **Fiscal Localization**
3. Select: **Thailand - Chart of Accounts**
4. Click **Save**

This will load:
- Thai GAAP Chart of Accounts (1xxxxx - 6xxxxx)
- VAT 7% taxes (Sales & Purchase)
- Withholding Tax configurations

---

### Step 2: Verify Tax Configuration

Go to **Invoicing** → **Configuration** → **Taxes**

You should see:
| Tax Name | Rate | Type |
|----------|------|------|
| VAT 7% (Output) | 7% | Sales |
| VAT 7% (Input) | 7% | Purchase |
| WHT 3% | 3% | Purchase |
| WHT 5% | 5% | Purchase |
| WHT 10% | 10% | Purchase |

---

### Step 3: Configure Bank Accounts

Go to **Invoicing** → **Configuration** → **Bank Accounts**

Verify these Thai banks are configured:
- ธนาคารไทยพาณิชย์ (SCB) - A/C: 123-4-56789-0
- ธนาคารกสิกรไทย (KBank) - A/C: 098-7-65432-1

---

### Step 4: Configure POS

Go to **Point of Sale** → **Configuration** → **Point of Sale**

Available POS configs:
- **ร้านเฟอร์นิเจอร์** (Furniture Store)
- **ร้านเสื้อผ้า** (Clothing Store)  
- **ร้านเบเกอรี่** (Bakery)

#### For each POS:
1. Click the POS name
2. Under **Connected Payment Methods**, add:
   - Cash (เงินสด)
   - Bank (เงินโอน/บัตรเครดิต)
   - PromptPay (พร้อมเพย์) - Create new payment method

3. Enable features:
   - ☑️ Product Configurator
   - ☑️ Coupons & Promotions
   - ☑️ Loyalty Program
   - ☑️ Product Discounts

---

### Step 5: Configure Thai VAT Settings

Go to **Settings** → **Invoicing** → **Taxes**

**Default Taxes:**
- Default Sale Tax: **VAT 7% Output**
- Default Purchase Tax: **VAT 7% Input**

**Tax Cloud:**
- Leave unchecked (not applicable for Thailand)

---

### Step 6: Configure Fiscal Year

Go to **Invoicing** → **Accounting** → **Fiscal Years**

Create if not exists:
```
Name: ปีงบประมาณ 2567 (2024)
Start Date: 2024-01-01
End Date: 2024-12-31
Status: Open
```

---

### Step 7: Configure Withholding Tax

Go to **Invoicing** → **Configuration** → **Withholding Tax**

Common Thai WHT types:
| Type | Rate | Use for |
|------|------|---------|
| ค่าบริการ | 3% | Service fees |
| ค่าเช่า | 5% | Rent |
| เงินปันผล | 10% | Dividends |
| ดอกเบี้ย | 15% | Interest |

---

### Step 8: Configure Document Sequences

Go to **Invoicing** → **Configuration** → **Sequences**

Set Thai-style prefixes:
- Customer Invoice: INV/2567/
- Vendor Bill: BILL/2567/
- Receipt: RCPT/2567/
- Payment: PAY/2567/

---

### Step 9: Configure POS Receipt (Thai Style)

Go to **Point of Sale** → **Configuration** → **Settings**

**Receipt Header:**
```
บริษัท ตัวอย่าง จำกัด
123 ถนนสุขุมวิท กรุงเทพฯ 10110
เลขประจำตัวผู้เสียภาษี: 0105532012345
โทร: 02-123-4567
```

**Receipt Footer:**
```
ขอบคุณที่ใช้บริการ
Thank you for your business
ติดต่อสอบถาม: info@example.co.th
```

---

### Step 10: Configure Accounting Dashboard

Go to **Invoicing** → **Overview**

Verify journals are set up:
- Sales (ลูกหนี้การค้า)
- Purchase (เจ้าหนี้การค้า)
- Cash (เงินสด)
- Bank (ธนาคาร)

---

## 🧪 Testing Your Setup

### Test 1: Create a Sales Invoice
1. Go to **Invoicing** → **Customers** → **Invoices**
2. Click **Create**
3. Select customer: **ลูกค้า ร้านค้าทั่วไป**
4. Add product: **สินค้าทั่วไป A**
5. Check that VAT 7% is auto-applied
6. Confirm invoice

### Test 2: Record a Payment
1. Click **Register Payment**
2. Select Journal: Cash
3. Amount: (full amount)
4. Click **Create Payment**

### Test 3: Open POS Session
1. Go to **Point of Sale** → **Dashboard**
2. Click **New Session** on "ร้านเฟอร์นิเจอร์"
3. Add products to cart
4. Click **Payment**
5. Select **Cash** payment method
6. Click **Validate**
7. Print receipt

### Test 4: Check VAT Report
1. Go to **Invoicing** → **Reporting** → **Tax Report**
2. Select period: This month
3. View VAT 7% Output (Sales) and Input (Purchase)

---

## 📊 Key Thai Accounting Features

### Chart of Accounts Structure
```
1xxxxx - สินทรัพย์ (Assets)
   11xxxx - สินทรัพย์หมุนเวียน
   12xxxx - ลูกหนี้
   15xxxx - สินค้าคงเหลือ
   16xxxx - สินทรัพย์ถาวร

2xxxxx - หนี้สิน (Liabilities)
   21xxxx - เจ้าหนี้
   22xxxx - ภาษีขาย

3xxxxx - ส่วนของผู้ถือหุ้น (Equity)

4xxxxx - รายได้ (Revenue)
   41xxxx - รายได้จากการขาย

5xxxxx - ค่าใช้จ่าย (Expenses)
   51xxxx - ต้นทุนขาย
```

### Thai Tax Forms Supported
- **ภ.พ.30** - VAT Report (Monthly)
- **ภ.ง.ด.1** - Withholding Tax Summary
- **ภ.ง.ด.3** - Individual Withholding Tax
- **ภ.ง.ด.53** - Corporate Withholding Tax

---

## 🔗 Integration Points

| Module | Integration |
|--------|-------------|
| Sales | Auto-create invoices from SO |
| Purchase | Auto-create bills from PO |
| Inventory | Real-time COGS posting |
| POS | Real-time sales posting to GL |
| POS + Inventory | Deduct stock on POS sale |

---

## ⚠️ Important Notes

1. **Currency**: THB (Thai Baht) is the default
2. **Date Format**: DD/MM/YYYY (Thai format)
3. **Language**: Toggle between Thai and English using user preferences
4. **Rounding**: 0.01 THB (Satang)
5. **Tax ID**: 13 digits for companies
6. **Branch**: "สำนักงานใหญ่" (Head Office) = 00000

---

## 🆘 Troubleshooting

### Issue: VAT not calculated
**Solution:** Check product's "Customer Taxes" field

### Issue: POS not opening
**Solution:** Ensure a payment method is configured

### Issue: Can't post invoice
**Solution:** Check Chart of Accounts is loaded

### Issue: Receipt not printing Thai
**Solution:** Check printer supports UTF-8

---

## 📚 Next Steps

You're ready to use the system! Refer to **COURSE_OUTLINE.md** for training content.

For additional help:
- [Odoo Thai Community](https://www.facebook.com/groups/odoothailand/)
- [Thai Revenue Department](https://www.rd.go.th/)
