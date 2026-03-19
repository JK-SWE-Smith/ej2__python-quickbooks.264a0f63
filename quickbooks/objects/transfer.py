from .base import Ref, QuickbooksManagedObject, QuickbooksTransactionEntity, LinkedTxnMixin
from ..mixins import DeleteMixin


class Transfer(DeleteMixin, QuickbooksManagedObject,
    QuickbooksTransactionEntity, LinkedTxnMixin):
    """
    QBO definition: A Transfer represents a transaction where funds are moved between two accounts from the
    company's QuickBooks chart of accounts.
    """
    class_dict = {'FromAccountRef': Ref, 'ToAccountRef': Ref}
    qbo_object_name = 'Transfer'

    def __init__(self):
        """Initialize Transfer object"""
        self.FromAccountRef = None
        self.ToAccountRef = None

    def __str__(self):
        """Return string representation of Transfer"""
        return "Transfer"
