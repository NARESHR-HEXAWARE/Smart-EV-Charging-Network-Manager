import unittest
from decimal import Decimal
from datetime import datetime
from dao.rules import *
from dao.service import EVServiceImpl
from unittest.mock import Mock
from entity import Station
class RulesTests(unittest.TestCase):
    def test_nonoverlap(self): self.assertIsNone(reservation_rules(False,True,'Available'))
    def test_overlap(self):
        with self.assertRaises(OverlapError): reservation_rules(True,True,'Available')
    def test_compatible(self): self.assertIsNone(reservation_rules(False,True,'Available'))
    def test_incompatible(self):
        with self.assertRaises(CompatibilityError): reservation_rules(False,False,'Available')
    def test_available(self): self.assertIsNone(reservation_rules(False,True,'Available'))
    def test_maintenance(self):
        with self.assertRaises(MaintenanceError): reservation_rules(False,True,'Maintenance')
    def test_wallet_enough(self): self.assertEqual(invoice('10','12',Decimal('120')),Decimal('120.00'))
    def test_wallet_low(self):
        with self.assertRaises(InsufficientWalletError): invoice('10','12',Decimal('119.99'))
    def test_invoice_rounding(self): self.assertEqual(invoice('1.235','10.01',Decimal('100')),Decimal('12.36'))
    def test_confirm(self): self.assertEqual(transition('Requested','Confirmed'),'Confirmed')
    def test_complete(self): self.assertEqual(transition('Confirmed','Completed'),'Completed')
    def test_cancel(self): self.assertEqual(transition('Confirmed','Cancelled'),'Cancelled')
    def test_invalid_transition(self):
        with self.assertRaises(LifecycleError): transition('Cancelled','Completed')
    def test_invalid_date(self):
        with self.assertRaises(ValidationError): slot(datetime(2027,1,2),datetime(2027,1,1))
    def test_empty(self):
        with self.assertRaises(ValidationError): text(' ')
    def test_negative(self):
        with self.assertRaises(ValidationError): number('-1')
    def test_nonfinite(self):
        with self.assertRaises(ValidationError): number('NaN')
    def test_missing(self):
        c=Mock(); c.execute.return_value.fetchone.return_value=None
        with self.assertRaises(NotFoundError): EVServiceImpl._one(c,'SELECT id FROM Station WHERE id=?',999)
    def test_entity_properties(self):
        s=Station(); s.name='Test'; self.assertEqual(s.name,'Test')
    def test_rollback(self):
        conn=Mock(); s=EVServiceImpl(conn,Mock())
        with self.assertRaises(ValueError):
            with s.tx(): raise ValueError('test')
        conn.rollback.assert_called_once(); conn.commit.assert_not_called(); conn.cursor.return_value.close.assert_called_once()
    def test_commit(self):
        conn=Mock(); s=EVServiceImpl(conn,Mock())
        with s.tx(): pass
        conn.commit.assert_called_once(); conn.rollback.assert_not_called()
