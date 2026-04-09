#!/usr/bin/env python3
"""
Odoo 18 Thai Business Configuration Script
Configures Finance, Accounting, and POS for Thai context
"""

import xmlrpc.client
import logging

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

# Odoo Connection Settings
URL = 'http://localhost:8069'
DB = 'odoo-thai-accounting'
USERNAME = 'admin'
PASSWORD = 'admin'

def connect():
    """Connect to Odoo via XML-RPC"""
    common = xmlrpc.client.ServerProxy(f'{URL}/xmlrpc/2/common')
    uid = common.authenticate(DB, USERNAME, PASSWORD, {})
    if not uid:
        raise Exception("Authentication failed!")
    models = xmlrpc.client.ServerProxy(f'{URL}/xmlrpc/2/object')
    return uid, models

def configure_company(uid, models):
    """Configure Thai company information"""
    logger.info("Configuring company information...")
    
    try:
        company_id = models.execute_kw(DB, uid, PASSWORD, 'res.company', 'search', [[['id', '=', 1]]])[0]
        
        country_id = models.execute_kw(DB, uid, PASSWORD, 'res.country', 'search', [[['code', '=', 'TH']]])[0]
        
        company_data = {
            'name': 'บริษัท ตัวอย่าง จำกัด (Example Company Ltd.)',
            'street': '123 ถนนสุขุมวิท',
            'street2': 'แขวงคลองเตย',
            'city': 'กรุงเทพมหานคร',
            'zip': '10110',
            'country_id': country_id,
            'phone': '+66 2 123 4567',
            'email': 'info@example.co.th',
            'website': 'www.example.co.th',
            'vat': '0105532012345',
            'company_registry': '0105532012345',
        }
        
        models.execute_kw(DB, uid, PASSWORD, 'res.company', 'write', [[company_id], company_data])
        logger.info("✓ Company configured with Thai business info")
    except Exception as e:
        logger.warning(f"⚠ Company config: {e}")

def configure_taxes(uid, models):
    """Configure Thai Taxes (VAT 7% and Withholding Tax)"""
    logger.info("Checking tax configuration...")
    
    try:
        company_id = models.execute_kw(DB, uid, PASSWORD, 'res.company', 'search', [[['id', '=', 1]]])[0]
        
        # Get existing taxes
        taxes = models.execute_kw(DB, uid, PASSWORD, 'account.tax', 'search_read', 
                                   [[['company_id', '=', company_id]]], 
                                   {'fields': ['name', 'amount', 'type_tax_use']})
        
        logger.info(f"✓ Found {len(taxes)} taxes configured:")
        for tax in taxes[:5]:  # Show first 5
            logger.info(f"  - {tax['name']}: {tax['amount']}% ({tax['type_tax_use']})")
        
        if len(taxes) > 5:
            logger.info(f"  ... and {len(taxes) - 5} more")
            
    except Exception as e:
        logger.warning(f"⚠ Tax check: {e}")

def configure_bank_accounts(uid, models):
    """Configure Thai bank accounts"""
    logger.info("Configuring bank accounts...")
    
    try:
        company_id = models.execute_kw(DB, uid, PASSWORD, 'res.company', 'search', [[['id', '=', 1]]])[0]
        partner_id = models.execute_kw(DB, uid, PASSWORD, 'res.partner', 'search', [[['id', '=', 1]]])[0]
        
        # Check if banks exist
        existing_banks = models.execute_kw(DB, uid, PASSWORD, 'res.bank', 'search', [[]])
        
        if len(existing_banks) < 2:
            # Create Thai banks
            banks = [
                {'name': 'ธนาคารไทยพาณิชย์ (SCB)', 'bic': 'SICOTHBK'},
                {'name': 'ธนาคารกสิกรไทย (KBank)', 'bic': 'KASITHBK'},
                {'name': 'ธนาคารกรุงเทพ (BBL)', 'bic': 'BKKBTHBK'},
                {'name': 'ธนาคารกรุงไทย (KTB)', 'bic': 'KRTHTHBK'},
            ]
            
            bank_ids = []
            for bank in banks:
                try:
                    bank_id = models.execute_kw(DB, uid, PASSWORD, 'res.bank', 'create', [bank])
                    bank_ids.append(bank_id)
                except:
                    pass
            
            # Create partner bank accounts
            bank_accounts = [
                {'acc_number': '123-4-56789-0', 'bank_id': bank_ids[0], 'partner_id': partner_id, 'company_id': company_id},
                {'acc_number': '098-7-65432-1', 'bank_id': bank_ids[1], 'partner_id': partner_id, 'company_id': company_id},
            ]
            
            for acc in bank_accounts:
                try:
                    models.execute_kw(DB, uid, PASSWORD, 'res.partner.bank', 'create', [acc])
                except:
                    pass
            
            logger.info(f"✓ Created Thai bank accounts")
        else:
            logger.info(f"✓ Banks already configured")
    except Exception as e:
        logger.warning(f"⚠ Bank config: {e}")

def configure_pos(uid, models):
    """Configure Point of Sale for Thai business"""
    logger.info("Configuring Point of Sale...")
    
    try:
        company_id = models.execute_kw(DB, uid, PASSWORD, 'res.company', 'search', [[['id', '=', 1]]])[0]
        
        # Check POS configs
        pos_configs = models.execute_kw(DB, uid, PASSWORD, 'pos.config', 'search_read', 
                                        [[]], {'fields': ['name']})
        
        if not pos_configs:
            # Create POS configuration
            journal_ids = models.execute_kw(DB, uid, PASSWORD, 'account.journal', 'search', 
                                            [[['company_id', '=', company_id], ['type', '=', 'sale']]])
            
            if journal_ids:
                pos_data = {
                    'name': 'ร้านค้าหลัก (Main Shop)',
                    'company_id': company_id,
                    'journal_id': journal_ids[0],
                    'iface_tax_included': 'subtotal',
                    'iface_tipproduct': False,
                    'module_pos_discount': True,
                    'module_pos_loyalty': True,
                }
                
                try:
                    pos_id = models.execute_kw(DB, uid, PASSWORD, 'pos.config', 'create', [pos_data])
                    logger.info(f"✓ POS 'ร้านค้าหลัก' created")
                except Exception as e:
                    logger.warning(f"⚠ POS create: {e}")
        else:
            logger.info(f"✓ Found {len(pos_configs)} POS configs: {[p['name'] for p in pos_configs]}")
    except Exception as e:
        logger.warning(f"⚠ POS config: {e}")

def create_sample_products(uid, models):
    """Create sample products for training"""
    logger.info("Creating sample products...")
    
    try:
        # Get categories
        categories = models.execute_kw(DB, uid, PASSWORD, 'product.category', 'search_read', 
                                       [[]], {'fields': ['name']})
        
        if categories:
            category_id = categories[0]['id']
            
            # Check existing products
            existing = models.execute_kw(DB, uid, PASSWORD, 'product.product', 'search_count', [[]])
            
            if existing < 15:  # Create if not many products
                products = [
                    {'name': 'สินค้าทั่วไป A', 'list_price': 100.0, 'standard_price': 70.0, 'type': 'product', 'categ_id': category_id, 'default_code': 'PROD-A'},
                    {'name': 'สินค้าทั่วไป B', 'list_price': 250.0, 'standard_price': 180.0, 'type': 'product', 'categ_id': category_id, 'default_code': 'PROD-B'},
                    {'name': 'สินค้าทั่วไป C', 'list_price': 500.0, 'standard_price': 350.0, 'type': 'product', 'categ_id': category_id, 'default_code': 'PROD-C'},
                    {'name': 'ค่าบริการ', 'list_price': 1000.0, 'standard_price': 0.0, 'type': 'service', 'categ_id': category_id, 'default_code': 'SERV-001'},
                ]
                
                created = 0
                for prod in products:
                    try:
                        models.execute_kw(DB, uid, PASSWORD, 'product.product', 'create', [prod])
                        created += 1
                    except:
                        pass
                
                logger.info(f"✓ Created {created} sample products")
            else:
                logger.info(f"✓ Found {existing} products already")
    except Exception as e:
        logger.warning(f"⚠ Product create: {e}")

def create_partners(uid, models):
    """Create sample Thai customers and vendors"""
    logger.info("Creating sample partners...")
    
    try:
        country_th = models.execute_kw(DB, uid, PASSWORD, 'res.country', 'search', [[['code', '=', 'TH']]])[0]
        
        partners = [
            {'name': 'ลูกค้า ร้านค้าทั่วไป', 'company_type': 'person', 'customer_rank': 1, 'country_id': country_th, 'vat': '1100801023456'},
            {'name': 'บริษัท ลูกค้า จำกัด', 'company_type': 'company', 'customer_rank': 1, 'country_id': country_th, 'vat': '0105551023456'},
            {'name': 'ผู้จำหน่าย รายใหญ่', 'company_type': 'company', 'supplier_rank': 1, 'country_id': country_th, 'vat': '0105533087654'},
            {'name': 'ร้านค้าท้องถิ่น', 'company_type': 'company', 'supplier_rank': 1, 'country_id': country_th, 'vat': '3100705023456'},
        ]
        
        created = 0
        for partner in partners:
            existing = models.execute_kw(DB, uid, PASSWORD, 'res.partner', 'search', [[['name', '=', partner['name']]]])
            if not existing:
                try:
                    models.execute_kw(DB, uid, PASSWORD, 'res.partner', 'create', [partner])
                    created += 1
                except:
                    pass
        
        if created > 0:
            logger.info(f"✓ Created {created} sample partners")
    except Exception as e:
        logger.warning(f"⚠ Partner create: {e}")

def main():
    logger.info("=" * 60)
    logger.info("Odoo 18 Thai Business Configuration")
    logger.info("=" * 60)
    
    try:
        uid, models = connect()
        logger.info(f"Connected as admin (ID: {uid})")
        
        configure_company(uid, models)
        configure_taxes(uid, models)
        configure_bank_accounts(uid, models)
        configure_pos(uid, models)
        create_sample_products(uid, models)
        create_partners(uid, models)
        
        logger.info("=" * 60)
        logger.info("✅ Configuration completed!")
        logger.info("=" * 60)
        logger.info("\n📋 Next manual steps:")
        logger.info("1. Go to Settings → Invoicing → Fiscal Localization")
        logger.info("2. Select 'Thailand - Chart of Accounts'")
        logger.info("3. Install Thai accounting reports if available")
        logger.info("4. Configure POS: Point of Sale → Configuration → POS")
        logger.info("5. Open POS session to test")
        
    except Exception as e:
        logger.error(f"Configuration failed: {e}")
        raise

if __name__ == '__main__':
    main()
