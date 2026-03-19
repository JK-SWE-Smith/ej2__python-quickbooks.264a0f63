from .base import QuickbooksManagedObject, QuickbooksTransactionEntity, Ref, CustomField, MetaData


class CompanyCurrency(QuickbooksManagedObject, QuickbooksTransactionEntity):
    """
    QBO definition: Applicable only for those companies that enable multicurrency, a companycurrency object
    defines a currency that is active in the QuickBooks Online company. One or more companycurrency objects
    are active based on the company's multicurrency business requirements and correspond to the list
    displayed by the Currency Center in the QuickBooks Online UI
    """
    class_dict = {'CustomField': CustomField, 'MetaData': MetaData}
    qbo_object_name = 'CompanyCurrency'

    def __init__(self):
        """Initialize a CompanyCurrency object"""
        super(CompanyCurrency, self).__init__()

    def __str__(self):
        """Return string representation of the currency"""
        return self.Code or self.Name or str(self.Id) or self.qbo_object_name

    def to_ref(self):
        """Convert to a Ref object for use in other QuickBooks entities"""
        return Ref(value=self.Id, name=self.Code or self.Name)
