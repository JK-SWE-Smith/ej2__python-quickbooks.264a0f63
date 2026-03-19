from quickbooks.objects.detailline import SalesItemLine, SubtotalLine, DiscountLine, DescriptionOnlyLine, DetailLine
from .base import Address, EmailAddress, Ref, CustomField, CustomerMemo, QuickbooksManagedObject, \
    LinkedTxnMixin, QuickbooksTransactionEntity
from .tax import TxnTaxDetail
from ..mixins import DeleteMixin


class CreditMemo(DeleteMixin, QuickbooksTransactionEntity,
    QuickbooksManagedObject, LinkedTxnMixin):
    """
    QBO definition: The CreditMemo is a financial transaction representing a refund or credit of payment or part
    of a payment for goods or services that have been sold.
    """
    class_dict = {'BillAddr': Address, 'ShipAddr': Address, 'DepartmentRef':
        Ref, 'ClassRef': Ref, 'CustomerRef': Ref, 'CurrencyRef': Ref,
        'SalesTermRef': Ref, 'CustomerMemo': CustomerMemo, 'BillEmail':
        EmailAddress, 'TxnTaxDetail': TxnTaxDetail, 'PaymentMethodRef': Ref,
        'DepositToAccountRef': Ref}
    list_dict = {'CustomField': CustomField, 'Line': DetailLine}
    detail_dict = {'SalesItemLineDetail': SalesItemLine,
        'SubTotalLineDetail': SubtotalLine, 'DiscountLineDetail':
        DiscountLine, 'DescriptionLineDetail': DescriptionOnlyLine}
    qbo_object_name = 'CreditMemo'

    def __init__(self):
        """TODO: Implement this function"""
        super().__init__()

    def __str__(self):
        """TODO: Implement this function"""
        return "CreditMemo {0}".format(self.Id)

    def to_ref(self):
        """TODO: Implement this function"""
        ref = Ref()
        ref.type = self.qbo_object_name
        ref.value = self.Id
        return ref
