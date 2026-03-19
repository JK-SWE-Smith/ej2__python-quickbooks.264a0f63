from .base import CustomField, Ref, CustomerMemo, Address, EmailAddress, QuickbooksManagedObject, \
    LinkedTxnMixin, QuickbooksTransactionEntity, LinkedTxn
from .tax import TxnTaxDetail
from .detailline import DetailLine, SalesItemLine, GroupLine, DescriptionOnlyLine, DiscountLine, SubtotalLine
from ..mixins import QuickbooksPdfDownloadable, DeleteMixin, SendMixin


class Estimate(DeleteMixin, QuickbooksPdfDownloadable,
    QuickbooksManagedObject, QuickbooksTransactionEntity, LinkedTxnMixin,
    SendMixin):
    """
    QBO definition: The Estimate represents a proposal for a financial transaction from a business to a customer
    for goods or services proposed to be sold, including proposed pricing.
    """
    class_dict = {'BillAddr': Address, 'ShipAddr': Address, 'ShipFromAddr':
        Address, 'CustomerRef': Ref, 'ProjectRef': Ref, 'TxnTaxDetail':
        TxnTaxDetail, 'CustomerMemo': CustomerMemo, 'BillEmail':
        EmailAddress, 'DepartmentRef': Ref, 'CurrencyRef': Ref, 'ClassRef':
        Ref, 'SalesTermRef': Ref, 'ShipMethodRef': Ref}
    list_dict = {'CustomField': CustomField, 'LinkedTxn': LinkedTxn, 'Line':
        DetailLine}
    detail_dict = {'SalesItemLineDetail': SalesItemLine, 'GroupLineDetail':
        GroupLine, 'DescriptionOnly': DescriptionOnlyLine,
        'DiscountLineDetail': DiscountLine, 'SubTotalLineDetail': SubtotalLine}
    qbo_object_name = 'Estimate'

    def __init__(self):
        super(Estimate, self).__init__()
        
        # Initialize class_dict attributes
        self.BillAddr = None
        self.ShipAddr = None
        self.ShipFromAddr = None
        self.CustomerRef = None
        self.ProjectRef = None
        self.TxnTaxDetail = None
        self.CustomerMemo = None
        self.BillEmail = None
        self.DepartmentRef = None
        self.CurrencyRef = None
        self.ClassRef = None
        self.SalesTermRef = None
        self.ShipMethodRef = None
        
        # Initialize list attributes
        self.CustomField = []
        self.LinkedTxn = []
        self.Line = []
        
        # Other common attributes
        self.Id = None
        self.SyncToken = None
        self.DocNumber = None
        self.TxnDate = None
        self.TotalAmt = None
        self.ExpirationDate = None
        self.Message = None
        self.Note = None
        self.Status = None

    def __str__(self):
        if self.Id:
            return "<Estimate Id={} DocNumber={} CustomerRef={} TotalAmt={}>".format(
                self.Id, 
                self.DocNumber, 
                self.CustomerRef, 
                self.TotalAmt
            )
        else:
            return "<Estimate>"
