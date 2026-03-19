from .base import Ref, QuickbooksManagedObject, QuickbooksTransactionEntity


class Item(QuickbooksManagedObject, QuickbooksTransactionEntity):
    """
    QBO definition: An item is a thing that your company buys, sells, or re-sells,
    such as products and services. An item is shown as a line on an invoice or other sales
    form. The Item.Type attribute, which specifies how the item is used, has one of
    the following values:

    Inventory - This type tracks merchandise that your business purchases, stocks,
    and re-sells as inventory. QuickBooks tracks the current number of inventory items in stock,
    cost of goods sold, and the asset value of the inventory after the purchase and sale
    of every item.

    Service - This type tracks services that you charge on the purchase and tracks
    merchandise you sell and buy that is not tracked as inventory. For example, specialized
    labor, consulting hours, and professional fees.
    """
    class_dict = {'AssetAccountRef': Ref, 'ExpenseAccountRef': Ref,
        'IncomeAccountRef': Ref, 'ParentRef': Ref, 'SalesTaxCodeRef': Ref,
        'PurchaseTaxCodeRef': Ref}
    qbo_object_name = 'Item'

    def __init__(self):
        """Initialize an Item object with common QuickBooks Item attributes."""
        self.Id = None
        self.Name = None
        self.Type = None
        self.Description = None
        self.UnitPrice = None
        self.PurchaseCost = None
        self.QtyOnHand = None
        self.InvStartDate = None
        self.TrackQtyOnHand = None
        self.IsActive = None
        self.SyncToken = None
        self.SalesTaxCodeRef = None
        self.PurchaseTaxCodeRef = None
        self.AssetAccountRef = None
        self.ExpenseAccountRef = None
        self.IncomeAccountRef = None
        self.ParentRef = None

    def __str__(self):
        """Return string representation of the Item."""
        if self.Name:
            return self.Name
        elif self.Id:
            return str(self.Id)
        return ''

    def to_ref(self):
        """Convert Item to a Ref object for use in other QuickBooks entities."""
        return Ref(value=self.Id, name=self.Name)
