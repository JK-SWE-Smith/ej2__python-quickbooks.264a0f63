from quickbooks.objects.detailline import DetailLine, ItemBasedExpenseLine, AccountBasedExpenseLine, \
    TDSLine
from .base import Ref, LinkedTxn, QuickbooksManagedObject, QuickbooksTransactionEntity, \
    LinkedTxnMixin, Address
from .tax import TxnTaxDetail
from ..mixins import DeleteMixin


class Bill(DeleteMixin, QuickbooksManagedObject,
    QuickbooksTransactionEntity, LinkedTxnMixin):
    """
    QBO definition: A Bill entity is an AP transaction representing a request-for-payment from a third party for
    goods/services rendered and/or received.
    """
    class_dict = {'SalesTermRef': Ref, 'CurrencyRef': Ref, 'APAccountRef':
        Ref, 'VendorRef': Ref, 'AttachableRef': Ref, 'DepartmentRef': Ref,
        'TxnTaxDetail': TxnTaxDetail, 'VendorAddr': Address}
    list_dict = {'Line': DetailLine, 'LinkedTxn': LinkedTxn}
    detail_dict = {'ItemBasedExpenseLineDetail': ItemBasedExpenseLine,
        'AccountBasedExpenseLineDetail': AccountBasedExpenseLine,
        'TDSLineDetail': TDSLine}
    qbo_object_name = 'Bill'

    def __init__(self):
        """Initialize the Bill object."""
        super(Bill, self).__init__()

    def __str__(self):
        """Return string representation of the Bill."""
        return "Bill {0}".format(self.Id)

    def to_linked_txn(self):
        """Convert Bill to LinkedTxn for linking with other transactions."""
        linked_txn = LinkedTxn()
        linked_txn.TxnId = self.Id
        linked_txn.TxnType = 'Bill'
        return linked_txn

    def to_ref(self):
        """Convert Bill to Ref for referencing in other objects."""
        ref = Ref()
        ref.type = 'Bill'
        ref.value = self.Id
        if hasattr(self, 'DocNumber') and self.DocNumber:
            ref.name = self.DocNumber
        return ref
