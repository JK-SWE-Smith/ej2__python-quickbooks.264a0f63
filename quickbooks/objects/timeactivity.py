from .base import Ref, QuickbooksManagedObject, QuickbooksTransactionEntity, LinkedTxnMixin, AttachableRef
from ..mixins import DeleteMixin


from .base import Ref, QuickbooksManagedObject, QuickbooksTransactionEntity, LinkedTxnMixin, AttachableRef
from ..mixins import DeleteMixin


class TimeActivity(DeleteMixin, QuickbooksManagedObject,
    QuickbooksTransactionEntity, LinkedTxnMixin):
    """
    QBO definition: The TimeActivity entity represents a record of time worked by a vendor or employee.
    """
    class_dict = {'VendorRef': Ref, 'CustomerRef': Ref, 'DepartmentRef':
        Ref, 'EmployeeRef': Ref, 'ItemRef': Ref, 'ClassRef': Ref,
        'AttachableRef': AttachableRef}
    qbo_object_name = 'TimeActivity'

    def __init__(self):
        """Initialize TimeActivity object"""
        super().__init__()

    def __str__(self):
        """Return string representation of TimeActivity"""
        return "TimeActivity"
