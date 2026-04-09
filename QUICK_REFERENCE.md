# Odoo 18 Thai Accounting - Quick Reference Card

## 🚀 Quick Start

```bash
# Navigate to setup directory
cd odoo18-setup

# Start all services
podman-compose up -d

# Access Odoo
open http://localhost:8069

# Stop services
podman-compose down

# View logs
podman-compose logs -f
```

---

## 📊 Default Access

| Item | Value |
|------|-------|
| URL | http://localhost:8069 |
| Database | thai_accounting_demo |
| Username | admin@example.com |
| Password | admin |

---

## 🔧 Essential Modules (Install Order)

1. **base** (Auto-installed)
2. **account** (Invoicing)
3. **account_accountant** (Full Accounting)
4. **l10n_th** (Thailand Localization)
5. **l10n_th_reports** (Thai Reports)

---

## 🇹🇭 Thai Chart of Accounts Structure

```
1xxxxx - Assets (สินทรัพย์)
   11xxx - Current Assets
   12xxx - Receivables
   15xxx - Inventory
   16xxx - Fixed Assets

2xxxxx - Liabilities (หนี้สิน)
   21xxx - Payables
   22xxx - Tax Payables
   24xxx - Accruals

3xxxxx - Equity (ส่วนของผู้ถือหุ้น)
   31xxx - Share Capital
   32xxx - Retained Earnings

4xxxxx - Revenue (รายได้)
   41xxx - Sales Revenue
   42xxx - Service Revenue

5xxxxx - Expenses (ค่าใช้จ่าย)
   51xxx - COGS
   52xxx - Operating Expenses
```

---

## 💰 Thai Tax Configuration

### VAT 7%
```
Name: VAT 7% (Output)
Rate: 7%
Type: Sales
Tax Scope: Goods & Services

Name: VAT 7% (Input)
Rate: 7%
Type: Purchase
Tax Scope: Goods & Services
```

### Withholding Tax
```
Name: WHT 3%
Rate: 3%
Type: Purchase
Applies to: Service fees

Name: WHT 5%
Rate: 5%
Type: Purchase
Applies to: Rent
```

---

## 📑 Key Thai Reports

| Report | Path | Usage |
|--------|------|-------|
| VAT Report (ภ.พ.30) | Accounting → Reports → Tax Report | Monthly filing |
| Withholding Tax | Accounting → Reports → WHT | Monthly filing |
| Balance Sheet | Accounting → Reports → Financial Reports | Financial analysis |
| P&L Statement | Accounting → Reports → Financial Reports | Performance review |

---

## 🔑 Keyboard Shortcuts

| Action | Shortcut |
|--------|----------|
| Save | Ctrl + S |
| Discard | Ctrl + D |
| Create New | Ctrl + N |
| Edit | Ctrl + E |
| Delete | Ctrl + Shift + D |
| Search | Ctrl + K |
| Previous Record | Alt + ← |
| Next Record | Alt + → |

---

## 🐛 Common Issues & Solutions

### Issue: Cannot create database
**Solution:**
```bash
podman-compose restart db
sleep 10
podman-compose restart odoo
```

### Issue: Module not found
**Solution:** Update Apps List
```
Apps → Menu → Update Apps List
```

### Issue: Tax calculation incorrect
**Check:**
1. Tax configuration on product
2. Fiscal position settings
3. Partner tax ID

---

## 📞 Support Contacts

- **Odoo Help:** https://www.odoo.com/forum/help-1
- **Thai Odoo Community:** https://www.facebook.com/groups/odoothailand/
- **Revenue Department:** 0-2272-8000

---

## 📝 Pre-Course Checklist

- [ ] Podman installed
- [ ] Images pulled
- [ ] Containers running
- [ ] Database created
- [ ] Demo data loaded
- [ ] Thai modules installed
- [ ] Chart of accounts configured
- [ ] Tax rates set up
- [ ] Test transactions posted

---

*Keep this card handy during training!*
