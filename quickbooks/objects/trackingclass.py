from .base import QuickbooksManagedObject, QuickbooksTransactionEntity, Ref


class Class(QuickbooksManagedObject, QuickbooksTransactionEntity):
    """
    QBO definition: Classes provide a way to track different segments of the business so they're
    not tied to a particular client or project. For example, you can define classes to break down
    the income and expenses for each business segment. Classes are applied to individual detail
    lines of a transaction. This is in contrast to Department objects, which are applied to the
    entire transaction.
    """
    class_dict = {'ParentRef': Ref}
    qbo_object_name = 'Class'

    def __init__(self):
        """Initialize a Class object"""
        super().__init__()
        self.Name = None
        self.Id = None
        self.ParentRef = None
        self.Active = True

    def __str__(self):
        """Return string representation of the Class"""
        return self.Name if self.Name else ""

    def to_ref(self):
        """Convert to Ref object"""
        ref = Ref()
        ref.name = self.Name
        ref.value = self.Id
        return ref
